# /// script
# requires-python = ">=3.11"
# dependencies = ["markdown", "weasyprint"]
# ///
"""Render Markdown handouts to PDF: next to their source, except the sheets in this folder
(overview, vocabulary), which go to handouts/ at the repo root.

Usage:
  uv run instructor/handout-src/build_overview.py                 # handout-src/overview.md -> handouts/overview.pdf
  uv run instructor/handout-src/build_overview.py FILE.md [...]   # e.g. instructor/handout-src/vocabulary.md

The day overview uses overview.css; every other document uses sheet.css.
Relative image paths resolve from the Markdown file's own folder.
"""

import sys
from pathlib import Path

import markdown
from weasyprint import HTML

HERE = Path(__file__).parent


def build(src: Path) -> Path:
    css = HERE / ("overview.css" if src.resolve() == (HERE / "overview.md").resolve() else "sheet.css")
    body = markdown.markdown(src.read_text(), extensions=["tables", "md_in_html"])
    html = f"""<!doctype html>
<html><head><meta charset="utf-8">
<link rel="stylesheet" href="{css.resolve().as_uri()}"></head>
<body><img class="logo" src="{(HERE / 'dtu_logo.svg').resolve().as_uri()}" alt="DTU">{body}</body></html>"""
    out = src.with_suffix(".pdf")
    if src.resolve().parent == HERE.resolve():
        out = HERE.parent.parent / "handouts" / out.name
    HTML(string=html, base_url=str(src.parent.resolve())).write_pdf(out)
    return out


for arg in sys.argv[1:] or [str(HERE / "overview.md")]:
    print(f"wrote {build(Path(arg))}")
