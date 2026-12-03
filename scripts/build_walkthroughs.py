#!/usr/bin/env python3
"""
Build the narrated walkthroughs (docs/walkthroughs/) from docs-src/walkthroughs/.

A walkthrough plays in the browser: real screenshots, terminal output and agent
answers drawn as scenes, with one short narration clip per scene. There is no
video file, and the commands and prompts it shows come from the workbook itself.

    docs-src/walkthroughs/player.js, player.css     the player (copied as is)
    docs-src/walkthroughs/<name>.json               one walkthrough: its scenes
    docs-src/walkthroughs/<name>/media/             screenshots (.webp)
    docs-src/walkthroughs/<name>/answers/           agent answers from a real run (.md)
    docs-src/walkthroughs/<name>/audio/             narration clips, <hash>.mp3
    docs-src/walkthroughs/<name>/narration.json     each clip's length, and the workbook
                                                    text it was recorded against

Writes docs/walkthroughs/index.html, <name>.html and copies of the files above.
Run by scripts/build_docs.py. Clips are made by scripts/narrate_walkthroughs.py.

A scene takes workbook text by reference, so a workbook edit shows up in the
walkthrough at the next build:
    {"code": 3}                     the 3rd fenced code block of the scene's section
    {"code": 1, "section": "..."}   ... of another section
    {"prompt": true}                the section's 💬 Prompt block
    "verify" (a side card)          the section's ✅ Verify list, as cards
    "verify:2" or "verify:2,3"      only those items of it
A section is named by the start of its heading ("S.0", "Option A: Docker"); the
page's own title is one too, for the steps above its first exercise.

The build never fails on narration: a scene whose clip is missing is read by
the browser's own voice, and a scene whose workbook text changed since its clip
was recorded is listed as a warning, so the narration can be checked and redone.
"""

from __future__ import annotations

import hashlib
import html
import json
import re
import shutil
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "docs-src" / "walkthroughs"
WORKBOOK = ROOT / "docs-src" / "workbook"
OUT = ROOT / "docs" / "walkthroughs"
VOICE = "kokoro-v1.0/af_heart/1.05"  # the narration voice; part of each clip's hash
WORDS_PER_SECOND = 2.6  # an estimate for scenes the browser reads itself


def clip_hash(say: str) -> str:
    return hashlib.sha1(f"{VOICE}|{say}".encode()).hexdigest()[:12]


def text_hash(text: str) -> str:
    return hashlib.sha1(text.encode()).hexdigest()[:12]


class Workbook:
    """A workbook page, split into its headed sections."""

    def __init__(self, path: Path, built: Path):
        self.md = path.read_text(encoding="utf-8")
        self.built = built.read_text(encoding="utf-8") if built.exists() else ""
        self.page = built.name
        self.sections: list[tuple[int, str, str]] = []  # (level, heading, body)
        lines = self.md.split("\n")
        starts = []
        fence = False
        for n, line in enumerate(lines):
            if line.lstrip().startswith("```"):
                fence = not fence
            m = None if fence else re.match(r"^(#{1,5}) (.+)$", line)
            if m:
                starts.append((n, len(m.group(1)), m.group(2).strip()))
        for i, (n, level, heading) in enumerate(starts):
            end = next((s for s, lv, _ in starts[i + 1:] if lv <= level), len(lines))
            self.sections.append((level, heading, "\n".join(lines[n + 1:end])))

    def section(self, name: str) -> tuple[str, str]:
        for _, heading, body in self.sections:
            if heading.startswith(name):
                return heading, body
        raise SystemExit(f"Walkthrough: no workbook section starts with {name!r}")

    def anchor(self, heading: str) -> str:
        m = re.search(r'<h[1-5] id="([^"]+)">' + re.escape(html.escape(heading, quote=False)), self.built)
        return f"../workbook/{self.page}#{m.group(1)}" if m else f"../workbook/{self.page}"

    @staticmethod
    def blocks(body: str) -> list[str]:
        return [textwrap_dedent(b) for b in re.findall(r"^[ \t]*```[^\n]*\n(.*?)^[ \t]*```", body, re.S | re.M)]

    def ref(self, spec, section: str) -> str:
        """Resolve a workbook reference (or pass a literal string through)."""
        if isinstance(spec, str):
            return spec
        heading, body = self.section(spec.get("section", section))
        if spec.get("prompt"):
            after = body.split("💬 **Prompt:**", 1)
            if len(after) < 2:
                raise SystemExit(f"Walkthrough: {heading!r} has no prompt")
            return self.blocks(after[1])[0].rstrip("\n")
        blocks = self.blocks(body)
        n = spec["code"]
        if n > len(blocks):
            raise SystemExit(f"Walkthrough: {heading!r} has {len(blocks)} code blocks, not {n}")
        return blocks[n - 1].rstrip("\n")

    def verify(self, section: str) -> list[str]:
        heading, body = self.section(section)
        part = body.split("✅ **Verify**", 1)
        if len(part) < 2:
            raise SystemExit(f"Walkthrough: {heading!r} has no Verify list")
        items = []
        for line in part[1].split("\n")[1:]:
            m = re.match(r"^\d+\. (.+)$", line)
            if m:
                items.append(m.group(1))
            elif line.strip() and not line.startswith(" ") and items:
                break
        return items


def textwrap_dedent(text: str) -> str:
    lines = text.split("\n")
    indent = min((len(l) - len(l.lstrip()) for l in lines if l.strip()), default=0)
    return "\n".join(l[indent:] for l in lines)


def inline_md(text: str) -> str:
    """Bold, italics and code spans of a short workbook line, as HTML."""
    out = html.escape(text, quote=False)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", out)
    out = re.sub(r"\*([^*]+)\*", r"<i>\1</i>", out)
    return out


def build_one(spec_path: Path, books: dict[str, Workbook]) -> tuple[str, dict, list[str]]:
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    name = spec_path.stem
    folder = SRC / name
    book = books[spec["workbook"]]
    narration = {}
    if (folder / "narration.json").exists():
        narration = json.loads((folder / "narration.json").read_text(encoding="utf-8"))
    warnings = []
    scenes = []
    for sc in spec["scenes"]:
        section = sc["section"]
        heading, body = book.section(section)
        used = [heading]  # the workbook text this scene shows, for drift checks
        v = dict(sc["visual"])
        if v["type"] in ("term", "file"):
            lines = []
            for line in v.get("lines", []):
                cmd = book.ref(line["cmd"], section) if "cmd" in line else ""
                used.append(cmd)
                lines.append({"cmd": cmd, "out": line.get("out", ""), "hit": line.get("hit", "")})
            v["lines"] = lines
            if "text" in v:
                v["text"] = book.ref(v["text"], section)
                used.append(v["text"])
        elif v["type"] == "chat":
            v["prompt"] = book.ref(v["prompt"], section)
            used.append(v["prompt"])
            answer = (folder / "answers" / v["answer"]).read_text(encoding="utf-8")
            v["answer"] = markdown.markdown(answer, extensions=["fenced_code", "tables"])
        if "img" in v:
            v["img"] = [[f"{name}/media/{src}", at] for src, at in v["img"]]
        cards = []
        for card in sc.get("side", []):
            if isinstance(card, str) and card.startswith("verify"):
                items = book.verify(section)
                if ":" in card:  # "verify:2" or "verify:2,3": only those items
                    items = [items[int(n) - 1] for n in card.split(":", 1)[1].split(",")]
                for item in items:
                    used.append(item)
                    cards.append({"label": "Check", "html": inline_md(item)})
            else:
                cards.append({"label": card[0], "html": inline_md(card[1]), "warn": len(card) > 2})
        say = sc["say"]
        h = clip_hash(say)
        clip = narration.get("clips", {}).get(h)
        has_audio = clip is not None and (folder / "audio" / f"{h}.mp3").exists()
        if not has_audio:
            warnings.append(f"{name}/{sc['id']}: no narration clip, the browser's voice reads it")
        source = text_hash("\n".join(used))
        recorded = narration.get("sources", {}).get(sc["id"])
        if has_audio and recorded and recorded != source:
            warnings.append(f"{name}/{sc['id']}: workbook text in {heading!r} changed since the narration was recorded; check it")
        scenes.append({
            "id": sc["id"], "chip": sc.get("chip", section), "title": sc["title"], "href": book.anchor(heading),
            "say": say, "cap": sc.get("cap", say),
            "audio": f"{name}/audio/{h}.mp3" if has_audio else None,
            "dur": clip["dur"] if has_audio else round(len(say.split()) / WORDS_PER_SECOND, 2),
            "visual": v, "side": cards, "source": source,
        })
    data = {"title": spec["title"], "intro": spec.get("intro", ""), "workbook": f"../workbook/{book.page}",
            "chapters": spec.get("chapters", []), "scenes": scenes}
    return name, data, warnings


PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · BEWL with AI</title>
<meta name="description" content="{intro}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Code+Pro:wght@400;600&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="player.css">
</head>
<body>
<header class="wt-head"><a href="../">BEWL with AI</a> › <a href="index.html">Walkthroughs</a></header>
<main class="wt-main">
<h1>{title}</h1>
<p class="wt-intro">{intro} <a href="{workbook}">Open the workbook</a> to follow along.</p>
<div class="wt-player" data-src="{name}"></div>
<noscript><p>The walkthrough needs JavaScript. The full steps are in the <a href="{workbook}">workbook</a>.</p></noscript>
<h2>Transcript</h2>
<ol class="wt-transcript">{transcript}</ol>
</main>
<script type="application/json" id="wt-data">{data}</script>
<script src="player.js"></script>
</body>
</html>
"""

INDEX = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Walkthroughs · BEWL with AI</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Code+Pro:wght@400;600&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="player.css">
</head>
<body>
<header class="wt-head"><a href="../">BEWL with AI</a> › Walkthroughs</header>
<main class="wt-main">
<h1>Walkthroughs</h1>
<p class="wt-intro">Narrated walkthroughs of the workbook, with screens from a real run. Each plays in the browser and shows the workbook's current commands and prompts.</p>
<ul class="wt-list">{items}</ul>
</main>
</body>
</html>
"""


def main() -> list[str]:
    if not SRC.is_dir():
        return []
    books = {p.stem: Workbook(p, ROOT / "docs" / "workbook" / ("setup.html" if p.stem == "00-setup" else f"level-{int(p.stem[:2])}.html"))
             for p in WORKBOOK.glob("[0-9][0-9]-*.md")}
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    for asset in ("player.js", "player.css"):
        shutil.copy2(SRC / asset, OUT / asset)
    items, all_warnings = [], []
    # In workbook order (Setup, then Level 1, 2, ...), then by name.
    specs = sorted(SRC.glob("*.json"),
                   key=lambda p: (json.loads(p.read_text(encoding="utf-8"))["workbook"], p.stem))
    for spec_path in specs:
        name, data, warnings = build_one(spec_path, books)
        all_warnings += warnings
        folder = SRC / name
        for sub in ("media", "audio"):
            if (folder / sub).is_dir():
                shutil.copytree(folder / sub, OUT / name / sub)
        # Clips no scene uses any more are left out of the site.
        used = {s["audio"] for s in data["scenes"] if s["audio"]}
        for clip in (OUT / name / "audio").glob("*.mp3") if (OUT / name / "audio").is_dir() else []:
            if f"{name}/audio/{clip.name}" not in used:
                clip.unlink()
        transcript = "".join(
            f'<li><a href="{html.escape(s["href"])}">{html.escape(s["chip"])} · {html.escape(s["title"])}</a> {html.escape(s["cap"])}</li>'
            for s in data["scenes"])
        payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
        page = PAGE.format(title=html.escape(data["title"]), intro=html.escape(data["intro"]), workbook=data["workbook"],
                           name=name, transcript=transcript, data=payload)
        (OUT / f"{name}.html").write_text(page, encoding="utf-8")
        minutes = sum(s["dur"] + 0.9 for s in data["scenes"]) / 60
        items.append(f'<li><a href="{name}.html">{html.escape(data["title"])}</a> <span>{minutes:.0f} min · {len(data["scenes"])} scenes</span></li>')
        print(f"Wrote docs/walkthroughs/{name}.html ({len(data['scenes'])} scenes, {minutes:.1f} min)")
    (OUT / "index.html").write_text(INDEX.format(items="".join(items)), encoding="utf-8")
    for w in all_warnings:
        print(f"Walkthrough warning: {w}")
    return all_warnings


if __name__ == "__main__":
    main()
