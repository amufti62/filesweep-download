# Arabic version (hidden since 2026-12-28)

The site is English only, for the US, Canada, Australia and Europe. Nothing Arabic is served from `docs/`.

- `home-strings.js`: Arabic texts of the home page.
- `privacy-section.html`: Arabic section of the privacy page.
- Arabic guides: still in `tools/build_guides.py`; `PUBLISH_AR = True` builds them again.

To bring Arabic back, revert the commit that added this folder (language switch, `hreflang` tags, sitemap and
`llms.txt` entries come back with it), then re-check anything added to the site since.
