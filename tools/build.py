"""Build lecture slides: Markdown -> PPTX (build/) + HTML (docs/, GitHub Pages),
and worksheets: Markdown -> HTML for students (docs/) + HTML with solutions (build/).

Usage (from the Lectures folder):
    python tools/build.py                 build all sessions and worksheets
    python tools/build.py data-management/slides/session-01.md
    python tools/build.py data-management/worksheets/session-01.md
    python tools/build.py --preview ...   also export PPTX slides as PNG via PowerPoint (Windows)
    python tools/build.py --notes ...     include speaker notes in the HTML (not for publishing)
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import render_html  # noqa: E402
import render_pptx  # noqa: E402
import website  # noqa: E402
import worksheet  # noqa: E402
from slidemd import load_deck  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
COURSES = ["data-management", "it-management-eam", "data-analytics", "data-engineering-analytics-project", "advanced-programming"]  # metadata in <course>/course.json


def course_meta(course):
    f = ROOT / course / "course.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


def web_dir(course):
    """docs/<course> (GitHub Pages) - or build/<course>/web for courses with "publish": false in course.json,
    which are never written to docs/ and never listed on the website."""
    if course_meta(course).get("publish", True) is False:
        return ROOT / "build" / course / "web"
    return ROOT / "docs" / course


def load_private(course):
    """tools/local.json; keys of the form "key@<course>" (e.g. "lecturer@projektmanagement") override "key"."""
    local = ROOT / "tools" / "local.json"
    private = json.loads(local.read_text(encoding="utf-8")) if local.exists() else {}
    for k in [k for k in private if k.endswith("@" + course)]:
        private[k.rsplit("@", 1)[0]] = private[k]
    return {k: v for k, v in private.items() if "@" not in k}


def export_png(pptx, out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("*.png"):
        old.unlink()
    ps = (f"$app = New-Object -ComObject PowerPoint.Application; "
          f"$p = $app.Presentations.Open('{pptx}', $true, $false, $false); "
          f"$i = 1; foreach ($s in $p.Slides) {{ $s.Export('{out_dir}\\slide-' + $i.ToString('00') + '.png', 'PNG', 1600, 900); $i++ }}; "
          f"$p.Close()")
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True)


def build(src, args):
    course = src.parent.parent.name
    # private, gitignored: lecturer name for the PPTX title slide and values for
    # {{private:key|Fallback}} placeholders (e.g. partner company names) - PPTX only
    private = load_private(course)
    deck = load_deck(src, private)
    for k, v in private.items():
        if isinstance(v, str):
            deck.meta.setdefault(k, v)
    name = src.stem
    pptx = ROOT / "build" / course / f"{name}.pptx"
    render_pptx.render(deck, pptx)
    public = load_deck(src)  # public web version: placeholders get their fallback text
    html = web_dir(course) / f"{name}.html"
    render_html.render(public, html, include_notes=args.notes)
    ok = True
    for n, sl in enumerate(deck.slides, 1):
        for w in sl.warnings:
            ok = False
            print(f"  WARNING slide {n} '{sl.title}': {w}")
    print(f"built {course}/{name}: {len(deck.slides)} slides -> {pptx.relative_to(ROOT)}, {html.relative_to(ROOT)}"
          + ("" if ok else "  (see warnings)"))
    if args.preview:
        export_png(pptx, ROOT / "build" / "preview" / course / name)
    return course, name, deck


def build_worksheet(src):
    course = src.parent.parent.name
    private = load_private(course)
    name = src.stem.replace("session", "worksheet")
    worksheet.render(src, ROOT / "build" / course / f"{name}-solutions.html", solutions=True, private=private)
    out = web_dir(course) / f"{name}.html"
    _, n = worksheet.render(src, out)  # public: no solutions, fallback placeholders
    print(f"built {course}/{name}: {n} tasks -> {out.relative_to(ROOT)}, build/{course}/{name}-solutions.html")


def build_guide(src):
    """<course>/guides/<name>.md -> docs/<course>/<name>.html (public, same renderer as worksheets)."""
    course = src.parent.parent.name
    out = web_dir(course) / f"{src.stem}.html"
    _, n = worksheet.render(src, out)
    print(f"built {course}/{src.stem}: {n} steps -> {out.relative_to(ROOT)}")


def write_indexes(built):
    docs = ROOT / "docs"
    (docs / "assets").mkdir(parents=True, exist_ok=True)
    (docs / "assets" / "slides.css").write_text(render_html.css(), encoding="utf-8")
    (docs / "assets" / "worksheet.css").write_text(worksheet.css(), encoding="utf-8")
    (docs / ".nojekyll").write_text("", encoding="utf-8")
    old = docs / "assets" / "index.css"
    if old.exists():
        old.unlink()
    website.write(ROOT, docs, COURSES)
    for course in sorted({b[0] for b in built} | {p.parent.parent.name for p in ROOT.glob("*/worksheets/*.md")}):
        if web_dir(course).parent.name == course:  # unpublished course: local web copy with its own index
            write_local_index(course)


def write_local_index(course):
    """Minimal index page for an unpublished course (build/<course>/web/index.html)."""
    web, c = web_dir(course), course_meta(course)
    (web.parent / "assets").mkdir(parents=True, exist_ok=True)
    (web.parent / "assets" / "slides.css").write_text(render_html.css(), encoding="utf-8")
    (web.parent / "assets" / "worksheet.css").write_text(worksheet.css(), encoding="utf-8")
    rows = []
    for f in sorted(web.glob("session-*.html")):
        nn = f.stem.split("-")[1]
        ws = web / f"worksheet-{nn}.html"
        rows.append(f'<li><a href="{f.name}">{f.stem}</a>' + (f' · <a href="{ws.name}">{ws.stem}</a>' if ws.exists() else "") + "</li>")
    guides = "".join(f'<li><a href="{g.name}">{g.stem}</a></li>' for g in sorted(web.glob("*.html"))
                     if not g.stem.startswith(("session-", "worksheet-", "index")))
    web.mkdir(parents=True, exist_ok=True)
    (web / "index.html").write_text(
        f'<!doctype html><html lang="{c.get("lang", "en")}"><head><meta charset="utf-8"><title>{c.get("title", course)}</title>'
        f'<link rel="stylesheet" href="../assets/worksheet.css"></head><body><main><h1>{c.get("title", course)}</h1>'
        f'<p>Not published (local build only).</p><ul>{"".join(rows)}</ul><ul>{guides}</ul></main></body></html>',
        encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*")
    ap.add_argument("--preview", action="store_true")
    ap.add_argument("--notes", action="store_true")
    args = ap.parse_args()
    files = [Path(f).resolve() for f in args.files] or (sorted(ROOT.glob("*/slides/session-*.md"))
                                                         + sorted(ROOT.glob("*/slides/portfolio.md"))
                                                         + sorted(ROOT.glob("*/worksheets/session-*.md"))
                                                         + sorted(ROOT.glob("*/guides/*.md")))
    built = [build(f, args) for f in files if f.parent.name == "slides"]
    for f in files:
        if f.parent.name == "worksheets":
            build_worksheet(f)
        elif f.parent.name == "guides":
            build_guide(f)
    write_indexes(built)


if __name__ == "__main__":
    main()
