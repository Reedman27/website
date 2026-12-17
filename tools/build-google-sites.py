#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Reedman27
"""Rebuild google-sites.html from index.html.

google-sites.html is the same page as one self-contained file, for a Google Sites embed:
- the pfp and favicon are built in as data: images (no other files needed),
- the sticky nav bar is removed (in an embed it only takes up space),
- every link opens in a new tab (a link can't take over the page from inside the embed's frame),
- the fixed backgrounds become absolute, so the frame scrolls normally,
- a build stamp and a small self-update script are added (see UPDATER below).

Paste google-sites.html into Google Sites (Insert → Embed → Embed code) once. After that, a visitor whose
network can reach GitHub Pages gets the newest copy automatically; one whose network blocks it gets the
pasted copy.

Run it from the repo root after changing index.html, and commit both files:

    python3 tools/build-google-sites.py

Needs Pillow (python3-pillow) to shrink the pfp.
"""
import base64
import hashlib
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

# Self-update. The page is complete on its own, so it shows at once and works when GitHub is blocked.
# Afterwards it quietly fetches the copy on GitHub Pages; only if that copy has a different build stamp
# does it replace itself with it. Blocked, slow (8 s) or unchanged: nothing happens.
# The new copy carries this same script, sees its own stamp, and stops, so it never loops.
UPDATER = """<script>
(function () {
  var url = "https://reedman27.github.io/website/google-sites.html";
  var stamp = document.querySelector('meta[name="build"]');
  if (!stamp || !window.fetch) return;
  var ctl = window.AbortController ? new AbortController() : null;
  if (ctl) setTimeout(function () { ctl.abort(); }, 8000);
  fetch(url, { cache: "no-cache", signal: ctl ? ctl.signal : undefined })
    .then(function (r) { return r.ok ? r.text() : Promise.reject(r.status); })
    .then(function (html) {
      var m = html.match(/<meta name="build" content="([^"]+)"/);
      if (m && m[1] !== stamp.content) {
        document.open();
        document.write(html);
        document.close();
      }
    })
    .catch(function () {});
})();
</script>
"""
g = replace_once(g, "</body>", UPDATER + "</body>")

# The stamp is a hash of everything except the stamp itself, so it changes whenever the page does.
stamp = hashlib.sha256(g.encode()).hexdigest()[:12]
g = replace_once(g, "<title>Reedman27</title>", f'<title>Reedman27</title>\n<meta name="build" content="{stamp}">')
(root / "google-sites.html").write_text(g)
print(f"build stamp {stamp}")
print(f"wrote google-sites.html ({len(g.encode()) // 1024} KB)")
