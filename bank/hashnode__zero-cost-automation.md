# Zero-cost automation

# Building Automation That Costs Nothing But Time

I've spent the last three years automating repetitive tasks across freelance work, side projects, and daily life without paying for a single SaaS subscription. The stack I use today: GitHub Actions, cron jobs on a $5/month VPS (which hosts other things too), n8n self-hosted, and a lot of shell scripts. Total marginal cost for automation: zero.

## The Core Philosophy

Every paid automation tool — Zapier, Make, Pipedream — wraps the same primitives: HTTP requests, webhooks, scheduled triggers, and data transformation. The difference is they host the runtime and handle auth management. If you're willing to run your own infrastructure, you get the same capabilities without the per-task pricing.

My rule: if a workflow runs more than 50 times a month, it's cheaper to self-host. Most of mine run hundreds.

## The Stack That Costs Nothing Extra

**GitHub Actions** — 2,000 free minutes/month on private repos. I use this for:
- Daily database backups to S3-compatible storage (Backblaze B2 at $0.005/GB)
- Static site builds and deployments
- Running test suites on every push
- Scheduled API health checks with Slack alerts

**n8n self-hosted on a VPS** — The same $5 DigitalOcean droplet that runs my personal site handles 200+ workflow executions daily. n8n's fair-code license allows commercial self-hosting. I run it behind Caddy with automatic HTTPS.

**Systemd timers + shell scripts** — For the simplest things: log rotation, certificate renewal checks, disk space alerts. No orchestration overhead.

**SQLite + cron** — My "database" for tracking prices, uptime, and metrics. A single file, zero maintenance, queryable with standard SQL.

## A Real Workflow: Competitor Price Monitoring

I track pricing for 47 SaaS products across 12 competitors. Here's the complete setup:

**1. The scraper (Python, runs via GitHub Actions daily at 2 AM UTC):**
```python
import requests
from bs4 import BeautifulSoup
import sqlite3
import os

TARGETS = [
    {"name": "competitor_a", "url": "https://competitor-a.com/pricing", "selector": ".price-tier"},
    # ... 46 more
]

def scrape_price(url, selector):
    resp = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(resp.text, "html.parser")
    element = soup.select_one(selector)
    return element.get_text(strip=True) if element else None

conn = sqlite3.connect("prices.db")
conn.execute("""CREATE TABLE IF NOT EXISTS prices (
    competitor TEXT, tier TEXT, price TEXT, scraped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)""")

for target in TARGETS:
    price = scrape_price(target["url"], target["selector"])
    if price:
        conn.execute(
            "INSERT INTO prices (competitor, tier, price) VALUES (?, ?, ?)",
            (target["name"], "main", price)
        )

conn.commit()
conn.close()
```

**2. The alerting (n8n workflow, triggers on GitHub Actions workflow_dispatch):**
- Webhook receives JSON with competitor, old_price, new_price
- Calculates percentage change
- If > 10% change, posts to a private Discord channel via webhook
- Logs to the same SQLite DB for historical trend analysis

**3. The dashboard (static HTML + Chart.js, deployed to GitHub Pages):**
- Queries the SQLite DB via a tiny Go binary compiled to WASM (sql.js)
- Shows 90-day price trends per competitor
- Updates automatically when Actions pushes the DB file to the repo

Total monthly cost: $0. The VPS was already running. GitHub Actions minutes: ~15/month. B2 storage for DB backups: ~$0.02/month.

## The Hidden Costs Nobody Mentions

**Maintenance burden is real.** When GitHub Actions changes their runner images (they do this quarterly), my Python scraper breaks because `libxml2` versions shift. I spend ~2 hours/month fixing broken selectors, updating dependencies, rotating expired API tokens.

**No built-in retry logic.** n8n has it. GitHub Actions has `continue-on-error` but no exponential backoff. I wrote a wrapper script that retries failed steps 3 times with 30/60/120 second delays. It's 40 lines of bash I copy into every workflow.

**Observability is manual.** No pretty dashboards showing success rates, execution times, or failure patterns unless you build them. I have a separate n8n workflow that queries the GitHub API daily, calculates success rates per workflow, and alerts if any drops below 95%.

**Auth management doesn't exist.** Every API token, webhook secret, database password lives in GitHub Secrets or a `.env` file on the VPS. Rotating them means updating 12 different places. I've considered HashiCorp Vault but the operational overhead exceeds the pain of manual rotation.

## When I'd Pay For a Tool

If I needed:
- **Team collaboration** — sharing workflows, code review on automation, role-based access
- **Complex branching logic** — n8n handles this well, but visual debugging beats reading YAML
- **Enterprise integrations** — Salesforce, SAP, Workday connectors that take weeks to build correctly
- **Compliance requirements** — SOC2, HIPAA, audit trails

For solo work and small teams? The zero-cost stack handles 90% of what paid tools do.

## One Workflow Template to Start With

Create `.github/workflows/daily-backup.yml` in any repo:

```yaml
name: Daily Backup
on:
  schedule:
    - cron: '0 3 * * *'
  workflow_dispatch:

jobs:
  backup:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Create backup
        run: |
          tar -czf backup-$(date +%Y%m%d).tar.gz data/
      - name: Upload to B2
        env:
          B2_KEY_ID: ${{ secrets.B2_KEY_ID }}
          B2_APP_KEY: ${{ secrets.B2_APP_KEY }}
          B2_BUCKET: ${{ secrets.B2_BUCKET }}
        run: |
          pip install b2sdk
          python -c "
          from b2sdk.v2 import *
          info = InMemoryAccountInfo()
          api = B2Api(info)
          api.authorize_account('production', '$B2_KEY_ID', '$B2_APP_KEY')
          bucket = api.get_bucket_by_name('$B2_BUCKET')
          for f in __import__('glob').glob('backup-*.tar.gz'):
              bucket.upload_local_file(f, f)
          "
      - name: Clean old backups (keep 3
