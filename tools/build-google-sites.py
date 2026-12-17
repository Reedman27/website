#!/usr/bin/env python3
"""Rebuild google-sites.html from index.html.

google-sites.html is the same page as one self-contained file, for a Google Sites embed:
- the pfp and favicon are built in as data: images (no other files needed),
- the sticky nav bar is removed (in an embed it only takes up space),
- every link opens in a new tab (a link can't take over the page from inside the embed's frame),
- the fixed backgrounds become absolute, so the frame scrolls normally.

Run it from the repo root after changing index.html, and commit both files:

    python3 tools/build-google-sites.py

Needs Pillow (python3-pillow) to shrink the pfp.
"""
import base64
import io
import sys
from pathlib import Path

from PIL import Image

root = Path(__file__).resolve().parent.parent
page = (root / "index.html").read_text()


def replace_once(text, old, new):
    if text.count(old) < 1:
        sys.exit(f"build-google-sites: expected text not found in index.html: {old!r}")
    return text.replace(old, new)


# The pfp shrunk to 320 px JPEG (about 10 KB) keeps the file small enough to paste.
buf = io.BytesIO()
Image.open(root / "pfp.png").convert("RGB").resize((320, 320), Image.LANCZOS).save(
    buf, "JPEG", quality=86, optimize=True
)
pfp = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
fav = "data:image/png;base64," + base64.b64encode((root / "favicon.png").read_bytes()).decode()

g = page
g = replace_once(g, 'href="favicon.png"', f'href="{fav}"')
g = replace_once(g, 'src="pfp.png"', f'src="{pfp}"')
g = replace_once(g, "<title>Reedman27</title>", '<title>Reedman27</title>\n<base target="_blank">')
start, end = g.index("<nav>"), g.index("</nav>") + len("</nav>")
g = g[:start] + g[end:]
g = replace_once(g, 'href="#projects">', 'href="#projects" target="_self">')
g = replace_once(g, ".sky { position:fixed;", ".sky { position:absolute; min-height:100%;")
g = replace_once(g, "body { font-family", "html, body { min-height:100%; }\nbody { position:relative; font-family")
g = replace_once(g, ".blob { position:fixed;", ".blob { position:absolute;")

if "pfp.png" in g or "favicon.png" in g:
    sys.exit("build-google-sites: a file reference is left over")
(root / "google-sites.html").write_text(g)
print(f"wrote google-sites.html ({len(g.encode()) // 1024} KB)")
