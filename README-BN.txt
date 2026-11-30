NEXORA NEWS — SHIMUL MERGED FREE AUTO-NEWS VERSION

This ZIP combines the original NEXORA NEWS design with a GitHub Actions RSS updater.

UPLOAD ALL CONTENTS TO THE ROOT OF YOUR EXISTING REPOSITORY, replacing files when asked:
- index.html
- sw.js
- manifest.json
- README-BN.txt
- fetch_news.py
- news.json
- .github/workflows/update-news.yml

Then open GitHub repository > Actions > Update NEXORA News > Run workflow.
Wait for the workflow to finish successfully. It fetches Google News RSS and writes news.json.
GitHub Pages should then show the headlines. A scheduled run is configured every 30 minutes.

Free availability is subject to GitHub Actions limits and Google News RSS availability.
