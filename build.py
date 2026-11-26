#!/usr/bin/env python3
"""Build the static site: content/*.md  ->  public/*.html

Usage:
    python3 build.py              # build into public/
    python3 -m http.server -d public 8000   # view at http://localhost:8000

Each Markdown file may start with metadata lines, e.g.:
    title: Heterogeneous stock rats
    nav: Work
The rest of the file is the page body.
"""
import shutil
from pathlib import Path

import markdown

# ---- Site settings: edit these -------------------------------------------
SITE_NAME = "Crow Analytics LLC"          # TODO: replace with the registered LLC name
TAGLINE = "Genetics data analytics, powered by AI"
NAV = [                                    # (label, file) shown in the top menu
    ("Home", "index.html"),
    ("Services", "services.html"),
    ("Our work", "work.html"),
    ("Team", "team.html"),
    ("Contact", "contact.html"),
]
# ---------------------------------------------------------------------------

ROOT = Path(__file__).parent
CONTENT, STATIC, OUT = ROOT / "content", ROOT / "static", ROOT / "public"

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | {site}</title>
<link rel="icon" href="crow.svg">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header>
  <div class="wrap bar">
    <a class="brand" href="index.html"><img src="crow.svg" alt="" width="40" height="40"> {site}</a>
    <nav>{nav}</nav>
  </div>
  <div class="crows" aria-hidden="true"></div>
</header>
<main class="wrap">
{body}
</main>
<footer>
  <div class="crows" aria-hidden="true"></div>
  <div class="wrap">
    <p>{site} &middot; {tagline} &middot; <a href="contact.html">Contact</a></p>
  </div>
</footer>
</body>
</html>
"""


def render_nav(current_section):
    links = []
    for label, href in NAV:
        cls = ' class="active"' if label == current_section else ""
        links.append(f'<a href="{href}"{cls}>{label}</a>')
    return "\n".join(links)


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(STATIC, OUT)

    for src in sorted(CONTENT.glob("*.md")):
        md = markdown.Markdown(extensions=["meta", "tables", "attr_list", "md_in_html"])
        body = md.convert(src.read_text(encoding="utf-8"))
        meta = {k: v[0] for k, v in md.Meta.items()}
        page = TEMPLATE.format(
            title=meta.get("title", src.stem.title()),
            site=SITE_NAME,
            tagline=TAGLINE,
            nav=render_nav(meta.get("nav", "")),
            body=body,
        )
        (OUT / f"{src.stem}.html").write_text(page, encoding="utf-8")
        print(f"built {src.stem}.html")


if __name__ == "__main__":
    build()
