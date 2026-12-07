#!/usr/bin/env python3
"""
Build the course's GitHub Pages site (docs/) from docs-src/.

    python3 -m venv .venv && .venv/bin/pip install markdown beautifulsoup4
    .venv/bin/python scripts/build_docs.py

Writes:
    docs/workbook/index.html      the student workbook's start page
    docs/workbook/setup.html, level-1.html … level-14.html  one page per level (14 is the bonus)
    docs/workbook/ja/             the Japanese workbook, from docs-src/workbook/ja/ (see TRANSLATING.md there)
    docs/instructor/index.html    the instructor guide
    docs/instructor/schedule.html the two-day schedule
    docs/instructor/whats-new.html what's new compared to the original course
    docs/instructor/run-this-course.html  where a new trainer starts
    docs/instructor/demos.html    the instructor demo workbook's start page
    docs/instructor/demos-kickoff.html … demos-operations.html  one page per teaching block
    docs/screenshots/             copied from docs-src/workbook/screenshots/
    docs/walkthroughs/            the narrated walkthroughs (scripts/build_walkthroughs.py)

The landing page (docs/index.html) and the slides (docs/instructor/slides/)
are hand-written HTML and are not touched here.
"""

from __future__ import annotations

import hashlib
import html
import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import build_walkthroughs  # noqa: E402
from md_to_html import build_page, heading_ids  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "docs-src"
OUT = ROOT / "docs"

DAY_1 = ["00-setup", "01-users-permissions", "02-sites", "03-pages-navigation", "04-fragments", "05-design", "06-cms"]
DAY_2 = ["07-displaying-content", "08-commerce", "09-headless", "10-workflow", "11-search", "12-objects", "13-personalization"]
BONUS = ["14-bonus-ai-chatbot"]  # optional, after the course; listed under "Bonus"


# The workbook's own words, per language. The demo workbook is English only.
LABELS = {
    "en": {"bonus": "Bonus", "day": "Day {}", "start": "Start here", "of": "Level {} of 13", "bonus_level": "Bonus level",
           "prev": "← Previous", "next": "Next →", "back": "← Back to", "begin": "Start →",
           "pages": "Workbook pages", "untranslated": ""},
    "ja": {"bonus": "ボーナス", "day": "{}日目", "start": "はじめに", "of": "レベル {} / 13", "bonus_level": "ボーナスレベル",
           "prev": "← 前へ", "next": "次へ →", "back": "← 戻る", "begin": "開始 →",
           "pages": "ワークブックのページ",
           "untranslated": "ℹ️ **注:** このページはまだ日本語に翻訳されていないため、英語で表示しています。\n\n"},
}
NAMES = {"en": "English", "ja": "日本語"}


def day_label(day: int, lang: str = "en") -> str:
    words = LABELS[lang]
    return words["bonus"] if day == 3 else words["day"].format(day)


def page_name(source: str) -> str:
    """00-setup -> setup.html, 07-displaying-content -> level-7.html."""
    number = int(source.split("-", 1)[0])
    return "setup.html" if number == 0 else f"level-{number}.html"


def level_page_markdown(md: str, shots: str = "../screenshots/") -> str:
    """One level per page: '# Level' stays the page title, its '###'
    exercises become '##' and anything deeper moves up one level."""
    out, fence = [], False
    for line in md.splitlines():
        if line.lstrip().startswith("```"):
            fence = not fence
        if not fence and re.match(r"^#{3,4} ", line):
            line = line[1:]
        # "**Part 2 — Clara approves**" inside a multi-part exercise
        # becomes a sub-heading, so it stands out and shows in the sidebar.
        part = None if fence else re.match(r"^\*\*((?:Part|パート) \d+ — [^*]+)\*\*\s*$", line)
        if part:
            line = "### " + part.group(1)
        out.append(line)
    # Screenshots are referenced as screenshots/<file> from the workbook source.
    return "\n".join(out).replace("](screenshots/", "](" + shots)


def level_title(md: str) -> str:
    return re.search(r"^# (.+)$", md, re.M).group(1).strip()


def short_title(title: str) -> str:
    """'Level 3 — Pages, master pages and navigation' -> ('3', 'Pages, ...')."""
    head, _, rest = title.partition(" — ")
    return head.replace("Level ", "").replace("レベル ", ""), rest


def page_label(title: str, lang: str = "en") -> tuple[str, str]:
    """Sidebar label and position text for a page title."""
    number, rest = short_title(title)
    if number.isdigit():
        where = LABELS[lang]["bonus_level"] if int(number) > 13 else LABELS[lang]["of"].format(number)
        return f"{number} · {rest.split(':')[0]}", where
    label = number if rest else title.split(",")[0].split(":")[0]
    return label, label


def sidebar_nav(book: dict, pages: list[dict], current: str) -> str:
    """A collapsible list of every page of a book; open on the start page."""
    lang = book.get("lang", "en")
    words = LABELS[lang]
    links, position = [], words["start"]
    for day in sorted({page["day"] for page in pages}):
        links.append(f'<p class="day">{day_label(day, lang)}</p>')
        for page in pages:
            if page["day"] != day:
                continue
            label, where = page_label(page["title"], lang)
            cls = ""
            if page["file"] == current:
                cls = ' class="current"'
                position = where
            links.append(f'<a href="{page["file"]}"{cls}>{html.escape(label)}</a>')
    index = book["index"]
    start_cls = ' class="current"' if current == index else ""
    is_open = " open" if current == index else ""
    return (f'<details class="wb-levels"{is_open}><summary><span class="wb-levels-title">{book["name"]}</span> '
            f'<span class="wb-pos">{html.escape(position)}</span></summary>'
            f'<a href="{index}"{start_cls}>{words["start"]}</a>' + "".join(links) + "</details>")


def pager(book: dict, pages: list[dict], index: int) -> str:
    words = LABELS[book.get("lang", "en")]
    links = []
    if index > 0:
        prev = pages[index - 1]
        links.append(f'<a class="prev" href="{prev["file"]}"><span>{words["prev"]}</span>{html.escape(prev["title"])}</a>')
    else:
        links.append(f'<a class="prev" href="{book["index"]}"><span>{words["back"]}</span>{words["start"]}</a>')
    if index < len(pages) - 1:
        nxt = pages[index + 1]
        links.append(f'<a class="next" href="{nxt["file"]}"><span>{words["next"]}</span>{html.escape(nxt["title"])}</a>')
    return f'<nav class="wb-pager" aria-label="{words["pages"]}">' + "".join(links) + "</nav>"


def collect_ids(page_html: str) -> set[str]:
    return set(re.findall(r'\bid="([^"]+)"', page_html))


# The two books: the student workbook (one page per level) and the instructor
# demo workbook (one page per teaching block). Each source folder has a
# README.md for the start page and one numbered Markdown file per page.
STUDENT = {"name": "Workbook", "src": SRC / "workbook", "out": OUT / "workbook", "index": "index.html",
           "pages": [(n, 1) for n in DAY_1] + [(n, 2) for n in DAY_2] + [(n, 3) for n in BONUS], "file": page_name}
# The Japanese workbook: the same pages, translated in docs-src/workbook/ja/.
STUDENT_JA = dict(STUDENT, name="ワークブック", src=SRC / "workbook" / "ja", out=OUT / "workbook" / "ja", lang="ja",
                  original=STUDENT)
INSTRUCTOR = {"name": "Demo workbook", "src": SRC / "instructor" / "demos", "out": OUT / "instructor", "index": "demos.html",
              "pages": None, "file": lambda source: "demos-" + source.split("-", 1)[1] + ".html"}
INSTRUCTOR_DAY_2_FROM = "09-"  # demo pages from 09-level-7 on are Day 2
BONUS_DEMOS = {"level-14"}  # the bonus level's demo page, labelled like the workbook's


def book_pages(book: dict) -> list[tuple[str, int]]:
    if book["pages"] is not None:
        return book["pages"]
    names = sorted(p.stem for p in book["src"].glob("[0-9][0-9]-*.md"))
    return [(n, 3 if n.split("-", 1)[1] in BONUS_DEMOS else 2 if n >= INSTRUCTOR_DAY_2_FROM else 1) for n in names]


def build_book(book: dict) -> tuple[dict[str, str], callable]:
    """Build a book's start page and pages. Returns ({file name: html}, target)
    where target(anchor) gives the page (and #anchor) that holds an anchor."""
    lang = book.get("lang", "en")
    original = book.get("original")
    depth = "../../" if original else "../"  # a translation is one folder deeper
    words = LABELS[lang]
    pages = []
    for name, day in book_pages(book):
        path = book["src"] / f"{name}.md"
        en_path = original["src"] / f"{name}.md" if original else path
        if path.exists() or en_path.exists():
            md = translated(path, en_path, words) if original else path.read_text(encoding="utf-8")
            pages.append({"file": book["file"](name), "day": day, "title": level_title(md), "md": md, "en": en_path})

    built = {}
    index = book["index"]
    shots = depth + "screenshots/"
    readme_path = book["src"] / "README.md"
    readme = (translated(readme_path, original["src"] / "README.md", words) if original
              else readme_path.read_text(encoding="utf-8")).replace("](screenshots/", "](" + shots)
    readme_ids = matching_ids(original["src"] / "README.md", readme, lambda m: m) if original else None
    first = pages[0]
    start = (f'<nav class="wb-pager" aria-label="{words["pages"]}"><a class="next" href="{first["file"]}">'
             f'<span>{words["begin"]}</span>{html.escape(first["title"])}</a></nav>')
    built[index] = build_page(walkthroughs(readme, lang, depth), home=depth, sidebar_nav=sidebar_nav(book, pages, index),
                              after=start, lang=lang, switch=switch_link(book, index), ids=readme_ids)
    for i, page in enumerate(pages):
        crumb = f'<p class="wb-crumb"><a href="{index}">{book["name"]}</a> › {day_label(page["day"], lang)}</p>'
        md = level_page_markdown(page["md"], shots)
        ids = matching_ids(page["en"], md, level_page_markdown) if original else None
        built[page["file"]] = build_page(
            walkthroughs(md, lang, depth), home=depth,
            sidebar_nav=sidebar_nav(book, pages, page["file"]),
            before=crumb, after=pager(book, pages, i), lang=lang, switch=switch_link(book, page["file"]), ids=ids,
        )

    # Every id, and the page it's on; a page's own title id means the page itself.
    owner: dict[str, str] = {}
    for file, page_html in built.items():
        for anchor in collect_ids(page_html):
            owner.setdefault(anchor, file)
    titles = {re.search(r'<h1 id="([^"]+)"', h).group(1): f for f, h in built.items() if re.search(r'<h1 id="([^"]+)"', h)}

    def target(anchor: str) -> str | None:
        if anchor in titles:
            return titles[anchor]
        if anchor in owner:
            return f"{owner[anchor]}#{anchor}"
        return None

    # Same-page links that now point at another page.
    for file in list(built):
        def fix(m: re.Match) -> str:
            anchor = m.group(1)
            if anchor in collect_ids(built[file]) and anchor not in titles:
                return m.group(0)
            t = target(anchor)
            return f'href="{t}"' if t else m.group(0)
        built[file] = re.sub(r'href="#([^"]+)"', fix, built[file])

    # Old one-page links (start page #anchor) still arrive from bookmarks and
    # shared URLs: the start page forwards them to the right page.
    redirect = {a: target(a) for a in owner if owner[a] != index or a in titles}
    redirect = {a: t for a, t in redirect.items() if t and not t.startswith(index)}
    script = ("<script>(function(){var m=" + json.dumps(redirect, sort_keys=True) +
              ";var h=decodeURIComponent(location.hash.slice(1));if(h&&m[h]&&!document.getElementById(h)){location.replace(m[h]);}})();</script>")
    built[index] = built[index].replace("</head>", script + "\n</head>", 1)
    return built, target


def matching_ids(en_path: Path, md: str, prepare) -> list[str] | None:
    """The anchors of the English page, for its translation's headings in the
    same order, or None (with a warning) when their headings don't match up."""
    ids = heading_ids(prepare(en_path.read_text(encoding="utf-8")))
    count = len(heading_ids(md))
    if len(ids) != count:
        print(f"Translation warning: {en_path.name} has {len(ids)} headings and its translation {count}; "
              f"their anchors don't match")
        return None
    return ids


def source_sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:12]


SHA_LINE = re.compile(r"^<!-- source-sha: (\w+) -->\n")


def translated(path: Path, en_path: Path, words: dict) -> str:
    """A translated page's Markdown, or its English original with a note when
    there is no translation yet. Warns when the original changed since the
    translation (its source-sha line, written by --stamp)."""
    if not path.exists():
        en = en_path.read_text(encoding="utf-8")
        title, _, rest = en.partition("\n")
        return f"{title}\n\n{words['untranslated']}{rest}"
    md = path.read_text(encoding="utf-8")
    m = SHA_LINE.match(md)
    if not m:
        print(f"Translation warning: {path.relative_to(ROOT)} has no source-sha line; run build_docs.py --stamp once it's up to date")
    elif m.group(1) != source_sha(en_path):
        print(f"Translation warning: {en_path.relative_to(ROOT)} changed since {path.relative_to(ROOT)} was translated; "
              f"update the translation, then run build_docs.py --stamp")
    return SHA_LINE.sub("", md)


def stamp(book: dict) -> None:
    """Record the English file each translation matches (run after updating a translation)."""
    for path in sorted(book["src"].glob("*.md")):
        en_path = book["original"]["src"] / path.name
        if not en_path.exists():
            continue
        md = SHA_LINE.sub("", path.read_text(encoding="utf-8"))
        path.write_text(f"<!-- source-sha: {source_sha(en_path)} -->\n" + md, encoding="utf-8")
        print(f"Stamped {path.relative_to(ROOT)}")


def switch_link(book: dict, file: str) -> str:
    """The topbar link to the same page in the workbook's other language,
    keeping the reader's place (#anchor): the anchors are the same in both."""
    if book.get("lang", "en") == "ja":
        href, other = f"../{file}", "en"
    elif book is STUDENT:
        href, other = f"ja/{file}", "ja"
    else:
        return ""
    return (f'<a class="lang-switch" href="{href}" lang="{other}" hreflang="{other}" '
            f'onclick="this.href=this.href.split(\'#\')[0]+location.hash">{NAMES[other]}</a>')


WALKTHROUGH = re.compile(r"<!-- walkthrough: ([\w-]+) -->")


def walkthroughs(md: str, lang: str, depth: str) -> str:
    """Replace each '<!-- walkthrough: <name> -->' marker with that walkthrough's
    player, embedded in the page (in the page's language)."""
    if lang == "en":
        return md

    def player(m: re.Match) -> str:
        name = m.group(1)
        spec = SRC / "walkthroughs" / name / f"{lang}.json"
        if not spec.exists():
            print(f"Translation warning: no {lang} walkthrough {name}")
            return ""
        page = f"{depth}walkthroughs/{name}.{lang}.html"
        title = json.loads(spec.read_text(encoding="utf-8"))["title"]
        return (f'<figure class="wb-video"><iframe src="{page}?embed" title="{html.escape(title)}" loading="lazy" '
                f'allow="fullscreen; autoplay" allowfullscreen></iframe>'
                f'<figcaption>▶ {html.escape(title)} · <a href="{page}">ウォークスルーのページで開く</a></figcaption></figure>')
    return WALKTHROUGH.sub(player, md)


def rewrite_links(page_html: str, prefix: str, target) -> str:
    """Rewrite '<prefix>#anchor' links into a book to the page that holds the anchor."""
    # The link keeps its folder and drops the start page's file name:
    # "demos.html#x" -> "demos-level-2.html#x", "../workbook/#x" -> "../workbook/level-2.html#x".
    folder = prefix if prefix.endswith("/") else prefix[: prefix.rfind("/") + 1]

    def fix(m: re.Match) -> str:
        t = target(m.group(1))
        return f'href="{folder}{t}"' if t else m.group(0)
    return re.sub(r'href="' + re.escape(prefix) + r'#([^"]+)"', fix, page_html)


def write(path: Path, page: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(page, encoding="utf-8")
    print(f"Wrote {path.relative_to(ROOT)} ({len(page):,} bytes)")


# Each embedded walkthrough's height, sent by its player (player.js, in ?embed mode).
RESIZE = ("<script>window.addEventListener('message',function(e){var d=e.data;if(!d||d.type!=='wt-height')return;"
          "document.querySelectorAll('figure.wb-video iframe').forEach(function(f){if(f.contentWindow===e.source)"
          "{f.style.aspectRatio='auto';f.style.height=d.height+'px';}});});</script>")


def main() -> None:
    if "--stamp" in sys.argv:
        stamp(STUDENT_JA)
        return
    student, student_target = build_book(STUDENT)
    for file, page_html in student.items():
        write(OUT / "workbook" / file, page_html)
    japanese, _ = build_book(STUDENT_JA)
    for file, page_html in japanese.items():
        if "wb-video" in page_html:
            page_html = page_html.replace("</body>", RESIZE + "\n</body>", 1)
        write(OUT / "workbook" / "ja" / file, page_html)
    demos, demos_target = build_book(INSTRUCTOR)
    for old in (OUT / "instructor").glob("demos-*.html"):
        old.unlink()
    for file, page_html in demos.items():
        write(OUT / "instructor" / file, rewrite_links(page_html, "../workbook/", student_target))
    for name, source in (("index.html", "guide.md"), ("schedule.html", "schedule.md"), ("whats-new.html", "whats-new.md"), ("run-this-course.html", "run-this-course.md")):
        page_html = build_page((SRC / "instructor" / source).read_text(encoding="utf-8"), home="../")
        page_html = rewrite_links(page_html, "../workbook/", student_target)
        write(OUT / "instructor" / name, rewrite_links(page_html, "demos.html", demos_target))
    landing = OUT / "index.html"
    if landing.exists():
        updated = rewrite_links(landing.read_text(encoding="utf-8"), "workbook/", student_target)
        updated = rewrite_links(updated, "instructor/demos.html", demos_target)
        if updated != landing.read_text(encoding="utf-8"):
            write(landing, updated)
    shots = SRC / "workbook" / "screenshots"
    if shots.is_dir():
        shutil.copytree(shots, OUT / "screenshots", dirs_exist_ok=True)
    # After the workbook, whose built pages give the walkthroughs their links.
    build_walkthroughs.main()


if __name__ == "__main__":
    main()
