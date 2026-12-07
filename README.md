# Askar Yenglik — Software Engineering TSIS 01
A dependency-free static portfolio in Kazakh, Russian and English. The site uses three HTML pages, one stylesheet and one script. All public assets are under `site/`. `content.json` is the translation inventory; edit it and corresponding HTML together (no runtime dependency). `docs/first-output/` is the original prototype.

## Project links
- Hosted website: https://yenglik-askar.ct.ws/
- Repository: https://github.com/yenglikaskar/Website

The repository root also contains the deployed HTML, CSS, JS and SVG files. Keep those copies synchronized with `site/`.

## Run locally
Open `site/index.html` or run `python -m http.server 8000 --directory site` and visit http://localhost:8000. Tests: `python tests/check.py` (Python Playwright and Chromium required). No build step.

## Deploy
Create a free InfinityFree hosting account/subdomain, open File Manager > htdocs, upload only contents of `site/` (not the entire repository), enable HTTPS and verify all three pages. Record actual URL and release commit in 04_Demo.txt. Never upload reports, `.git`, or private files to the public web root. The original full submission archive contains `history.bundle` as a separate local backup; it is not required in this upload package.

## Before submission
Courses and the business analyst goal have been supplied by the owner. Confirm the exact name of Prometheus, major, previous school, activities, achievements and professional contact before submission. No unverified awards or grades have been invented. Add only safe public contact information. Obtain teacher checkpoints and real peer feedback. Run hosted tests; attach actual screenshots and update report, AI evidence and demo record. No login is implemented or required. No form; no server-side or personal-data processing. Original monogram and CSS artwork.
