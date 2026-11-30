NEXORA NEWS — FREE GITHUB AUTO FEED
This uses GitHub Actions on the public repository to fetch Google News RSS and update news.json every 30 minutes. The website reads news.json from the same GitHub Pages site, avoiding browser RSS proxy/CORS problems.

UPLOAD THESE FILES TO THE ROOT OF YOUR EXISTING REPOSITORY:
- index.html (replace)
- sw.js (replace)
- news.json (new)
- fetch_news.py (new)
- .github/workflows/update-news.yml (new; keep this exact folder path)

After committing:
1. Open the repository's Actions tab.
2. Select "Update NEXORA News".
3. Click "Run workflow" > "Run workflow" to start the first update.
4. Wait for the run to finish green.
5. Check that news.json has headlines, then open the Pages site and press Ctrl+Shift+R.
The schedule runs every 30 minutes; GitHub may delay scheduled runs.

If Actions are disabled, enable them in the repository Actions tab. This is intended for a public repository and uses GitHub-hosted runners. Availability and quotas are subject to GitHub's current free-plan limits. News content and links are provided by Google News RSS; verify reports at the original publisher.
