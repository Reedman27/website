# Reedman27 Website

**My personal landing page, packed into one self-contained HTML file.**

> Live at **https://reedman27.github.io/website/**. This project's home is
> [Forgejo](https://serverhat.tail973a97.ts.net:8443/Reedman27/website). The
> [GitHub copy](https://github.com/Reedman27/website) is a push mirror that only serves the site through GitHub Pages:
> changes made there are overwritten on the next sync.

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)

## About

This site is based on the [Whale Tech website](https://git.nidus.me.uk/whaletech07/website)
by **whaletech07** ([whalete.ch](https://whalete.ch/)). The upstream project spreads the site
over several files (`index.html`, `style.css`, `script.js`, `assets/`, …). This version puts all of it into a
single file, [`index.html`](index.html), and changes it:

- All CSS is inlined in one `<style>` block, so there's no separate stylesheet or script to serve
- Blue colour theme (`.blue-theme`) instead of the original colours
- My own content: Bio, Projects, Links, and Blog & Git cards
- Responsive layout for screens under 760px wide

External resources loaded at runtime: Google Fonts (Roboto) and Font Awesome 6.7.2 from cdnjs.

## Usage

There's no build step. Open the file in a browser, or serve it with any static web server:

```bash
python3 -m http.server 8000
```

Then go to `http://localhost:8000/`. The live copy is served by GitHub Pages from the `main` branch of the GitHub mirror.

## Development & AI Assistance

Repo setup and documentation were done with help from Claude Opus (Anthropic).
I review and test every change before it's committed.

## Contributing

This is a personal site, so I'm not looking for feature contributions. Fixes for typos or
layout bugs are welcome as issues or pull requests.

## Bugs and support

Open an issue on this repository.

## Project status

Live and maintained as my personal page.

## License and credits

Original design and layout © 2025 Whale Tech (whaletech07), released under the
[MIT License](https://git.nidus.me.uk/whaletech07/website/src/branch/main/LICENSE).
The credit is also kept in the HTML comment, the `credit` meta tag and the page footer.

Changes and single-file version © 2026 Reedman27, also under the MIT License. See [LICENSE](LICENSE).
