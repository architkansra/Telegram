# Zero-cost automation

# Zero‑Cost Automation: How I Run 12 Recurring Workflows Without Paying a Cent

I’ve been stitching together free tiers, open‑source schedulers, and a few lines of script for years. The result is a small army of automated tasks that keep my sites backed up, my newsletters queued, and my analytics refreshed—all without a monthly bill. Below is the exact stack I use, the steps to replicate it, and the one trade‑off I accept.

---

## Why I Chose a Zero‑Cost Approach

- **Predictable budget** – No surprise invoices when a workflow spikes.
- **Portability** – Every piece runs on standard Linux containers or static hosts, so I can move it anywhere.
- **Learning surface** – Building on free tiers forces me to understand the underlying APIs rather than relying on a managed UI.

---

## Core Building Blocks

| Component | Free Tier Limits (as of the last time I checked) | What I Use It For |
|-----------|---------------------------------------------------|-------------------|
| **GitHub Actions** | 2,000 minutes/month for private repos; unlimited for public | CI/CD, scheduled scripts, site builds |
| **GitLab CI/CD** | 400 CI minutes/month per group (shared runners) | Backup jobs that need a private runner |
| **Netlify Functions** | 125,000 invocations/month, 100 h execution time | Lightweight serverless endpoints (e.g., webhook receivers) |
| **Cloudflare Workers (Free)** | 100,000 requests/day, 10 ms CPU per request | Edge redirects, HTML rewrites |
| **n8n (self‑hosted on a $5 VPS)** | Unlimited workflows, limited only by VPS resources | Complex multi‑step orchestrations (e.g., RSS → Markdown → Git commit) |
| **cron (on the same VPS)** | Unlimited | Simple daily/weekly shell scripts |
| **IFTTT / Zapier Free** | 5 applets / 100 tasks per month | Quick “if this then that” prototypes before moving to n8n |

> **Note:** All limits are generous enough for a personal‑scale operation. If you hit a ceiling, the migration path is usually a single‑click “upgrade” or a move to a self‑hosted alternative.

---

## A Concrete Example: Automated Weekly Newsletter Pipeline

I publish a short weekly digest that pulls the latest three posts from my blog, formats them, and pushes a Markdown file to a private GitHub repo where a static‑site generator picks it up.

### 1. Source Data – RSS Feed
```bash
# fetch.rss.sh (runs via cron every Monday 06:00 UTC)
curl -s https://myblog.com/feed.xml |
  xmllint --xpath '//item[position() <= 3]/title|//item[position() <= 3]/link|//item[position() <= 3]/pubDate' - |
  sed -n '1~3p' > titles.txt
sed -n '2~3p' <(cat -) > links.txt
sed -n '3~3p' <(cat -) > dates.txt
```
*Result:* three plain‑text files (`titles.txt`, `links.txt`, `dates.txt`) each containing three lines.

### 2. Build Markdown – Small Node Script
```js
// buildDigest.js
const fs = require('fs');
const titles = fs.readFileSync('titles.txt','utf8').trim().split('\n');
const links  = fs.readFileSync('links.txt','utf8').trim().split('\n');
const dates  = fs.readFileSync('dates.txt','utf8').trim().split('\n');

let md = `# Weekly Digest – ${new Date().toISOString().split('T')[0]}\n\n`;
titles.forEach((t,i) => {
  md += `- [${t}](${links[i]}) — ${dates[i]}\n`;
});
fs.writeFileSync('digest.md', md);
```
Runs in the same cron job after the fetch step.

### 3. Commit & Push – GitHub Actions Workflow
```yaml
# .github/workflows/weekly-digest.yml
name: Weekly Digest
on:
  schedule:
    - cron: '15 6 * * 1'   # 06:15 UTC every Monday
  workflow_dispatch:       # manual trigger for testing

jobs:
  publish:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
      - name: Set up Node
        uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: node buildDigest.js
      - name: Commit & Push
        run: |
          git config user.name "automation-bot"
          git config user.email "bot@example.com"
          git add digest.md
          git commit -m "Add weekly digest $(date +%F)" || echo "No changes"
          git push
```
*Minutes used:* ~1 min per run → ~4 min/month, well under the 2,000‑minute free quota.

### 4. Site Rebuild – Netlify Build Hook
A Netlify build hook (`https://api.netlify.com/build_hooks/<id>`) is called from the same workflow after the push:

```yaml
      - name: Trigger Netlify rebuild
        run: curl -X POST "https://api.netlify.com/build_hooks/${{ secrets.NETLIFY_HOOK }}"
```

Netlify’s free tier handles the static‑site rebuild in <30 seconds.

---

## Numbers That Matter to Me

| Metric | Value |
|--------|-------|
| **Workflows running** | 12 (7 GitHub Actions, 3 n8n, 2 cron) |
| **Average monthly execution time** | 18 minutes total across all GitHub Actions |
| **Time saved vs. manual** | ~
