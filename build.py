#!/usr/bin/env python3
"""Render publish-your-website-on-vercel.md to a printable, styled PDF."""
import re, pathlib, markdown
from weasyprint import HTML, CSS

BASE = pathlib.Path(__file__).resolve().parent
SRC = BASE / "publish-your-website-on-vercel.md"
OUT = BASE / "publish-your-website-on-vercel.pdf"

text = SRC.read_text(encoding="utf-8")

# pull the H1 + subtitle out for the cover page
lines = text.splitlines()
title = lines[0].lstrip("# ").strip()
subtitle = ""
for ln in lines[1:]:
    s = ln.strip()
    if s.startswith("**"):
        subtitle = s.strip("*").strip()
        break

body_md = text.split("\n---\n", 1)[1]

md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "attr_list", "toc"],
                       extension_configs={"toc": {"toc_depth": "2-2"}})
body_html = md.convert(body_md)
toc_html = md.toc

# wrap tables so they can break across pages sanely
body_html = body_html.replace("<table>", '<table class="grid">')

# small tables stay on one page; large ones (glossary, troubleshooting) may split
def _table_cls(m):
    block = m.group(0)
    rows = block.count("<tr>")
    return block.replace('<table class="grid">',
                         '<table class="grid keep">' if rows <= 7 else '<table class="grid">')
body_html = re.sub(r'<table class="grid">.*?</table>', _table_cls, body_html, flags=re.S)

# long code blocks may split across pages; short ones must not
def _pre_cls(m):
    block = m.group(0)
    if block.count("\n") > 26:
        return block.replace("<pre>", '<pre class="long">')
    return block
body_html = re.sub(r"<pre>.*?</pre>", _pre_cls, body_html, flags=re.S)

CSS_TEXT = """
@page {
  size: A4;
  margin: 20mm 17mm 18mm 17mm;
  @bottom-center {
    content: counter(page);
    font-family: "Liberation Sans", sans-serif;
    font-size: 8.5pt;
    color: #8a949e;
  }
  @top-right {
    content: "Publishing your first website on Vercel";
    font-family: "Liberation Sans", sans-serif;
    font-size: 8pt;
    color: #b3bcc5;
  }
}
@page :first { margin: 0; @bottom-center { content: none; } @top-right { content: none; } }

html { font-family: "Liberation Sans", "DejaVu Sans", sans-serif; }
body { font-size: 10.2pt; line-height: 1.55; color: #1b1f24; }

/* ---------- cover ---------- */
.cover {
  page: cover;
  height: 297mm;
  padding: 55mm 24mm 24mm;
  background: linear-gradient(160deg, #0d2b45 0%, #123f63 55%, #0b63ce 100%);
  color: #fff;
  box-sizing: border-box;
}
.cover .kicker {
  font-size: 10pt; letter-spacing: 3px; text-transform: uppercase;
  color: #9fc7f5; margin-bottom: 14mm;
}
.cover h1 {
  font-size: 34pt; line-height: 1.1; margin: 0 0 8mm; color: #fff;
  border: none; padding: 0; font-weight: 700;
}
.cover .sub { font-size: 13pt; color: #d6e6f7; margin-bottom: 20mm; }
.cover .rule { width: 28mm; height: 3px; background: #4d9bff; margin-bottom: 20mm; }
.cover .meta { font-size: 10pt; color: #b9d2ea; line-height: 1.9; }

/* ---------- headings ---------- */
h1, h2, h3, h4 { font-weight: 700; color: #0d2b45; page-break-after: avoid; }
h1 {
  font-size: 19pt; margin: 0 0 6mm; padding-bottom: 3mm;
  border-bottom: 3px solid #0b63ce;
}
h2 {
  font-size: 14pt; margin: 9mm 0 3mm; padding-left: 3mm;
  border-left: 4px solid #0b63ce;
}
h3 { font-size: 11.5pt; margin: 6mm 0 2mm; color: #123f63; }
h4 { font-size: 10.5pt; margin: 4mm 0 1.5mm; }

p { margin: 0 0 3mm; }
strong { color: #0d2b45; }
hr { border: none; border-top: 1px solid #dfe5ea; margin: 6mm 0; }
.page-break { page-break-before: always; }

/* ---------- lists ---------- */
ul, ol { margin: 0 0 3mm; padding-left: 5.5mm; }
li { margin-bottom: 1.2mm; }

/* ---------- code ---------- */
code {
  font-family: "DejaVu Sans Mono", monospace;
  font-size: 8.6pt;
  background: #f1f4f7;
  padding: 0.5pt 2pt;
  border-radius: 2px;
  color: #0b3f6b;
}
pre {
  background: #f6f8fa;
  border: 1px solid #dde4ea;
  border-left: 3px solid #0b63ce;
  border-radius: 3px;
  padding: 3mm 3.5mm;
  margin: 0 0 4mm;
  page-break-inside: avoid;
  overflow-wrap: break-word;
}
pre.long { page-break-inside: auto; }
pre code {
  background: none; padding: 0; color: #1b2b3a;
  font-size: 7.9pt; line-height: 1.42;
  white-space: pre-wrap; word-break: break-word;
}

/* ---------- tables ---------- */
table.grid {
  width: 100%; border-collapse: collapse; margin: 0 0 4mm;
  font-size: 9pt; page-break-inside: auto;
}
table.grid th {
  background: #0d2b45; color: #fff; text-align: left;
  padding: 2mm 2.5mm; font-size: 8.8pt; font-weight: 700;
}
table.grid td {
  border-bottom: 1px solid #e2e8ee; padding: 2mm 2.5mm;
  vertical-align: top;
}
table.grid tr:nth-child(even) td { background: #f7f9fb; }
table.grid tr { page-break-inside: avoid; }
table.grid.keep { page-break-inside: avoid; }
table.grid thead { display: table-header-group; }

blockquote {
  margin: 0 0 4mm; padding: 2.5mm 4mm;
  background: #fff8e6; border-left: 3px solid #e8a800;
}
a { color: #0b63ce; text-decoration: none; }

/* ---------- TOC ---------- */
.toc { page-break-after: always; }
.toc h2 { border-left: 4px solid #0b63ce; }
.toc ul { list-style: none; padding-left: 0; }
.toc li { font-size: 10.5pt; margin-bottom: 2mm; border-bottom: 1px dotted #dfe5ea; padding-bottom: 1.5mm; }

.checklist td:last-child { text-align: center; font-size: 12pt; }
"""

cover = f"""
<div class="cover">
  <div class="kicker">A self-paced workbook</div>
  <h1>{title}</h1>
  <div class="rule"></div>
  <div class="sub">{subtitle}</div>
  <div class="meta">
    Eight lessons &middot; HTML &rarr; CSS &rarr; Vercel &rarr; GitHub<br>
    Every step explained, every error covered
  </div>
</div>
"""

toc_page = f'<div class="toc"><h2>What is inside</h2>{toc_html}</div>'

html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{title}</title></head>
<body>{cover}{toc_page}{body_html}</body></html>"""

(BASE / "_render.html").write_text(html, encoding="utf-8")
HTML(string=html, base_url=str(BASE)).write_pdf(OUT, stylesheets=[CSS(string=CSS_TEXT)])
print("wrote", OUT, OUT.stat().st_size, "bytes")

# rebuild the kid-friendly zip so it can never drift from starter-site/
import zipfile
ZIP = BASE / "my-first-website.zip"
if ZIP.exists():
    ZIP.unlink()
with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
    for p in sorted((BASE / "starter-site").rglob("*")):
        if p.is_file():
            z.write(p, p.relative_to(BASE / "starter-site"))
print("wrote", ZIP, ZIP.stat().st_size, "bytes")
