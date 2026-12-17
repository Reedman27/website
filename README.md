# Reedman27 Website

**My personal landing page: one HTML file in my Sunset colours.**

> Live at **https://reedman27.github.io/website/**. This project's home is
> [Forgejo](https://serverhat.tail973a97.ts.net:8443/Reedman27/website). The
> [GitHub copy](https://github.com/Reedman27/website) is a push mirror that only serves the site through GitHub Pages:
> changes made there are overwritten on the next sync.

![License: AGPL-3.0-or-later](https://img.shields.io/badge/license-AGPL--3.0--or--later-blue.svg) ![Old page: MIT](https://img.shields.io/badge/old%20page-MIT-lightgrey.svg)

## About

A single page in my Sunset colours (purple to pink to orange, the same as my profile picture): a hero with my
fedora pfp on a striped retro sun, an About section, project cards, and links to my blog, Git server, bot dashboard
and socials.

- `index.html`: the live site, with its CSS inlined and no JavaScript
- `pfp.png` and `favicon.png`: my profile picture, at 512 px and 64 px
- `google-sites.html`: the same page as **one self-contained file** (pfp and icon built in as `data:` images) for
  Google Sites. Paste it into **Insert → Embed → Embed code** once. It has no sticky nav bar, and every link opens in
  a new tab (`<base target="_blank">`), because a link can't take over the page from inside the embed's frame.
  **It updates itself:** the page shows straight away from the pasted copy, then quietly fetches the copy on GitHub
  Pages; only if that one has a different `<meta name="build">` stamp does it switch to it. If the network blocks
  GitHub (or it takes over 8 seconds), nothing happens and the pasted copy stays
- `tools/build-google-sites.py`: rebuilds `google-sites.html` (and its build stamp) from `index.html`. **Run it after
  every change to `index.html`** and commit both, or the Google Sites copy falls behind
- `site-reedman27.html`: the **old** page (the recoloured Whale Tech design), kept as it was before the redesign
- Works on phones (one column under 820px wide) and turns its animations off when the device asks for reduced motion

External resources loaded at runtime: Google Fonts (Outfit) and Font Awesome 6.7.2 from cdnjs.

Until December 2026 the site was a recoloured single-file version of the
[Whale Tech website](https://git.nidus.me.uk/whaletech07/website) by **whaletech07** ([whalete.ch](https://whalete.ch/)).
That page is kept as `site-reedman27.html`; the current page is a new design.

## Usage

There's no build step. Open the file in a browser, or serve it with any static web server:

```bash
python3 -m http.server 8000
```

Then go to `http://localhost:8000/` (or `/site-reedman27.html` for the old page). The live copy is served by GitHub Pages from the `main` branch of the GitHub mirror.

## Development & AI Assistance

The site design, repo setup and documentation were done with help from Claude Opus (Anthropic).
I review and test every change before it's committed.

## Contributing

This is a personal site, so I'm not looking for feature contributions. Fixes for typos or
layout bugs are welcome as issues or pull requests.

## Bugs and support

Open an issue on this repository.

## Project status

Live and maintained as my personal page.

## License and credits

© 2026 Reedman27. The site (`index.html`, `google-sites.html`, `pfp.png`, `favicon.png`, `tools/`) is under the
**GNU Affero General Public License v3.0 or later** ([`LICENSE`](LICENSE)). If you run a changed copy where others
can use it over a network, you have to offer them its source; the footer's "Source code" link does that here.

The old page, [`site-reedman27.html`](site-reedman27.html), stays under the **MIT License** ([`LICENSE-MIT`](LICENSE-MIT)):
it is based on the [Whale Tech website](https://git.nidus.me.uk/whaletech07/website) by **whaletech07**
([whalete.ch](https://whalete.ch/)), © 2025 Whale Tech, which is MIT. Its credit is also kept in the page's HTML
comment, `credit` meta tag and footer.

Before 2026-12-17 the whole repository was MIT; copies taken before then keep that licence.
