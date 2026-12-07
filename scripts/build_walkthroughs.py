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
    docs-src/walkthroughs/<name>/ja.json            the Japanese version (optional)
    docs-src/walkthroughs/<name>/narration.ja.json  ... and its clips' lengths

Writes docs/walkthroughs/index.html, <name>.html (<name>.ja.html for a
translated walkthrough) and copies of the files above.
Run by scripts/build_docs.py. Clips are made by scripts/narrate_walkthroughs.py.

A scene takes workbook text by reference, so a workbook edit shows up in the
walkthrough at the next build:
    {"code": 3}                     the 3rd fenced code block of the scene's section
    {"code": 1, "section": "..."}   ... of another section
    {"prompt": true}                the section's 💬 Prompt block
    "verify" (a side card)          the section's ✅ Verify (or ⭐ "Success looks like") list, as cards
    "verify:2" or "verify:2,3"      only those items of it
A section is named by the start of its heading ("S.0", "Option A: Docker"); the
page's own title is one too, for the steps above its first exercise.

A translation (<name>/ja.json) replaces the words, never the workbook text a
scene shows: commands, prompts, screenshots and agent answers stay as they are.
    {"title": ..., "intro": ..., "chapters": [labels, in order],
     "scenes": {"<scene id>": {"title", "chip", "say", "cap", "tag",
                               "items" (a title scene's list), "side" (all its cards)}}}
A scene's "side" in a translation replaces every card, the Verify ones too, and
the drift warning still covers the workbook text behind them.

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
# Per language: the narration voice (part of each clip's hash), the file suffix,
# and how long the browser's own voice takes to read a scene with no clip.
LANGS = {
    "en": {"voice": "kokoro-v1.0/af_heart/1.05", "suffix": "", "seconds": lambda t: len(t.split()) / 2.6},
    "ja": {"voice": "kokoro-v1.0/jf_alpha/1.1", "suffix": ".ja", "seconds": lambda t: len(t) / 7.5},
}
VOICE = LANGS["en"]["voice"]

# The page's own words, per language.
UI = {
    "en": {"site": "BEWL with AI", "list": "Walkthroughs", "open": "Open the workbook", "follow": "to follow along.",
           "noscript": "The walkthrough needs JavaScript. The full steps are in the", "workbook": "workbook", "end": ".",
           "transcript": "Transcript"},
    "ja": {"site": "BEWL with AI", "list": "ウォークスルー", "open": "ワークブックを開いて", "follow": "一緒に進めましょう。",
           "noscript": "ウォークスルーには JavaScript が必要です。すべての手順は", "workbook": "ワークブック", "end": "にあります。",
           "transcript": "トランスクリプト"},
}
NAMES = {"en": "English", "ja": "日本語"}  # each language, in its own words


def clip_hash(say: str, voice: str = VOICE) -> str:
    return hashlib.sha1(f"{voice}|{say}".encode()).hexdigest()[:12]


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
        part = re.split(r"✅ \*\*(?:Verify|Success looks like:)\*\*", body, maxsplit=1)
        if len(part) < 2:
            raise SystemExit(f"Walkthrough: {heading!r} has no Verify or Success list")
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


def languages(name: str) -> list[str]:
    """The languages a walkthrough has: English, plus each translation file."""
    return ["en"] + [lang for lang in LANGS if lang != "en" and (SRC / name / f"{lang}.json").exists()]


def build_one(spec_path: Path, books: dict[str, Workbook], lang: str = "en") -> tuple[str, dict, list[str]]:
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    name = spec_path.stem
    folder = SRC / name
    book = books[spec["workbook"]]
    conf = LANGS[lang]
    tr = {}
    if lang != "en":
        tr = json.loads((folder / f"{lang}.json").read_text(encoding="utf-8"))
        missing = [sc["id"] for sc in spec["scenes"] if sc["id"] not in tr.get("scenes", {})]
        if missing:
            raise SystemExit(f"Walkthrough: {name}/{lang}.json has no {', '.join(missing)}")
    narration = {}
    narration_path = folder / f"narration{conf['suffix']}.json"
    if narration_path.exists():
        narration = json.loads(narration_path.read_text(encoding="utf-8"))
    warnings = []
    scenes = []
    for sc in spec["scenes"]:
        if tr:
            t = tr["scenes"][sc["id"]]
            sc = dict(sc, **{k: t[k] for k in ("title", "chip", "say", "cap") if k in t})
            if "cap" not in t:
                sc.pop("cap", None)
            sc["visual"] = dict(sc["visual"], **{k: t[k] for k in ("items", "tag") if k in t})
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
        if tr and "side" in tr["scenes"][sc["id"]]:
            cards = [{"label": c[0], "html": inline_md(c[1]), "warn": len(c) > 2} for c in tr["scenes"][sc["id"]]["side"]]
        say = sc["say"]
        h = clip_hash(say, conf["voice"])
        clip = narration.get("clips", {}).get(h)
        has_audio = clip is not None and (folder / "audio" / f"{h}.mp3").exists()
        if not has_audio:
            warnings.append(f"{name}{conf['suffix']}/{sc['id']}: no narration clip, the browser's voice reads it")
        source = text_hash("\n".join(used))
        recorded = narration.get("sources", {}).get(sc["id"])
        if has_audio and recorded and recorded != source:
            warnings.append(f"{name}{conf['suffix']}/{sc['id']}: workbook text in {heading!r} changed since the narration was recorded; check it")
        scenes.append({
            "id": sc["id"], "chip": sc.get("chip", section), "title": sc["title"], "href": book.anchor(heading),
            "say": say, "cap": sc.get("cap", say),
            "audio": f"{name}/audio/{h}.mp3" if has_audio else None,
            "dur": clip["dur"] if has_audio else round(conf["seconds"](say), 2),
            "visual": v, "side": cards, "source": source,
        })
    chapters = spec.get("chapters", [])
    if tr.get("chapters"):
        chapters = [[label, ch[1]] for label, ch in zip(tr["chapters"], chapters)]
    workbook = f"../workbook/{book.page}"
    # A translated walkthrough links to the workbook in its language, when there is one:
    # the translated pages keep the English anchors, so only the folder changes.
    if lang != "en" and (ROOT / "docs" / "workbook" / lang / book.page).exists():
        workbook = f"../workbook/{lang}/{book.page}"
        for s in scenes:
            s["href"] = s["href"].replace("../workbook/", f"../workbook/{lang}/", 1)
    data = {"title": tr.get("title", spec["title"]), "intro": tr.get("intro", spec.get("intro", "")),
            "workbook": workbook, "lang": lang, "chapters": chapters, "scenes": scenes}
    return name, data, warnings


PAGE = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · BEWL with AI</title>
<meta name="description" content="{intro}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Code+Pro:wght@400;600&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="player.css">
<script>if (new URLSearchParams(location.search).has("embed") && window.parent !== window) document.documentElement.classList.add("wt-embed");</script>
</head>
<body>
<header class="wt-head"><a href="../">{ui[site]}</a> › <a href="{index}">{ui[list]}</a>{switch}</header>
<main class="wt-main">
<h1>{title}</h1>
<p class="wt-intro">{intro} <a href="{workbook}">{ui[open]}</a> {ui[follow]}</p>
<div class="wt-player" data-src="{name}"></div>
<noscript><p>{ui[noscript]} <a href="{workbook}">{ui[workbook]}</a>{ui[end]}</p></noscript>
<h2>{ui[transcript]}</h2>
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
        name = spec_path.stem
        folder = SRC / name
        for sub in ("media", "audio"):
            if (folder / sub).is_dir():
                shutil.copytree(folder / sub, OUT / name / sub)
        langs = languages(name)
        used = set()
        entry = ""
        for lang in langs:
            _, data, warnings = build_one(spec_path, books, lang)
            all_warnings += warnings
            used |= {s["audio"] for s in data["scenes"] if s["audio"]}
            ui = UI[lang]
            suffix = LANGS[lang]["suffix"]
            switch = ""
            for other in langs:
                if other != lang:
                    switch += (f' <a class="wt-lang" href="{name}{LANGS[other]["suffix"]}.html" lang="{other}" '
                               f'hreflang="{other}">{NAMES[other]}</a>')
            transcript = "".join(
                f'<li><a href="{html.escape(s["href"])}">{html.escape(s["chip"])} · {html.escape(s["title"])}</a> {html.escape(s["cap"])}</li>'
                for s in data["scenes"])
            payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
            page = PAGE.format(title=html.escape(data["title"]), intro=html.escape(data["intro"]), workbook=data["workbook"],
                               name=name, transcript=transcript, data=payload, lang=lang, ui=ui, switch=switch,
                               index="index.html" if lang == "en" else f"index.html#{name}")
            (OUT / f"{name}{suffix}.html").write_text(page, encoding="utf-8")
            minutes = sum(s["dur"] + 0.9 for s in data["scenes"]) / 60
            if lang == "en":
                entry = (f'<li id="{name}"><a href="{name}.html">{html.escape(data["title"])}</a> '
                         f'<span>{minutes:.0f} min · {len(data["scenes"])} scenes</span>')
            else:
                entry += (f' <a class="wt-lang" href="{name}{suffix}.html" lang="{lang}" hreflang="{lang}">'
                          f'{NAMES[lang]}</a>')
            print(f"Wrote docs/walkthroughs/{name}{suffix}.html ({len(data['scenes'])} scenes, {minutes:.1f} min)")
        items.append(entry + "</li>")
        # Clips no scene uses any more are left out of the site.
        for clip in (OUT / name / "audio").glob("*.mp3") if (OUT / name / "audio").is_dir() else []:
            if f"{name}/audio/{clip.name}" not in used:
                clip.unlink()
    (OUT / "index.html").write_text(INDEX.format(items="".join(items)), encoding="utf-8")
    for w in all_warnings:
        print(f"Walkthrough warning: {w}")
    return all_warnings


if __name__ == "__main__":
    main()
