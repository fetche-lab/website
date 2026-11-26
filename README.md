# Company website

A plain static website. Pages are written in Markdown and turned into HTML + CSS by a small Python script. No site generator, no frameworks.

## Layout

```
content/    one Markdown file per page (edit these)
static/     style.css, crow.svg (the repeating crow), images
build.py    converts content/*.md -> public/*.html; site name and menu live at the top
public/     generated output (not committed; rebuild any time)
```

## Build and view locally

```bash
pip install markdown            # once
python3 build.py
python3 -m http.server -d public 8000
# open http://localhost:8000
```

## Editing

- Each page starts with `title:` and `nav:` lines, then normal Markdown.
- Anything still to fill in is wrapped in `<span class="todo">…</span>` and shows up highlighted yellow. Find them all with `grep -rn todo content/`.
- Team photo: put the picture in `static/` (e.g. `team.jpg`) and change the `<img src=…>` line in `content/team.md`.
- Company name: change `SITE_NAME` in `build.py`.

## Content rules

- Focus on data analytics and AI. Do not mention coding or software development.
- GeneNetwork (GN) may be mentioned as experience. Do not list UTHSC or "guru" as experience.
- University of Tennessee may appear on project pages only alongside other institutes, never on its own.

## Publishing

On GitHub, `.github/workflows/pages.yml` rebuilds and publishes the site on every push to `main`
(one-time setup: repo Settings → Pages → Source: **GitHub Actions**).

`public/` is plain HTML and CSS, so it can also be copied to any other static host or web server.
