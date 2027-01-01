# Zero-cost automation

# Zero-Cost Automation: Building Workflows Without Spending a Dime

I've automated three different side projects entirely with free tiers. The longest-running has processed 47,000 webhook events over eighteen months without a single paid upgrade. Here's exactly how I did it.

## The Stack That Costs Nothing

**GitHub Actions** — 2,000 free minutes/month on private repos. I run a daily scraper that pulls pricing data from twelve competitors. The workflow file is thirty lines. It commits CSV diffs back to the repo, triggering a dependent workflow that updates a Google Sheet via Apps Script.

**Cloudflare Workers** — 100,000 requests/day free. My contact form handler, a URL shortener, and a webhook receiver for Stripe events all live here. Cold starts average 12ms. The KV namespace stores 1GB free — enough for 2 million short URLs.

**Supabase** — 500MB database, 1GB file storage, 2GB bandwidth. I use it as a Postgres backend for a newsletter signup flow. Row-level security handles the auth logic I'd otherwise write myself.

**n8n self-hosted on Fly.io** — The free allowance covers a small VM (256MB RAM, shared CPU) 24/7. I run twelve workflows: syncing Airtable to Notion, enriching leads with Clearbit's free tier, posting new blog articles to LinkedIn and Twitter via their APIs.

**UptimeRobot** — Fifty monitors, five-minute intervals. I point them at every Workers endpoint and the n8n instance. Webhook alerts go to a private Discord channel via a Cloudflare Worker that formats the payload.

## A Real Workflow: Competitor Price Tracking

Every morning at 6 AM UTC, a GitHub Action fires. It:

1. Spins up a Node container with Puppeteer
2. Visits twelve product pages (headless, no images, 45 seconds total)
3. Extracts price, availability, and SKU using CSS selectors I maintain in a JSON config
4. Commits a `prices/YYYY-MM-DD.csv` file
5. A second workflow triggers on that path, reads the CSV, compares against yesterday's file in the repo history
6. If any price changed >5%, it POSTs to a Cloudflare Worker
7. The Worker formats a message and sends it to Discord

Total monthly cost: $0. GitHub Actions uses ~400 minutes. Workers uses ~360 requests. The repo grows ~3MB/month.

## The Limitation Nobody Mentions

**Debugging distributed free-tier systems is miserable.**

When the price tracker missed a change last month, I had to check: GitHub Actions logs (retention: 90 days), Workers logs (retention: 7 days via wrangler tail), Discord audit log, Supabase query history. The bug was a selector change on one site — the Puppeteer script threw, but the workflow didn't fail because I used `continue-on-error: true` for resilience. The error was buried in a successful run's logs.

Paid platforms give you centralized observability. Here, you build it yourself or you fly blind.

## What I'd Do Differently

I'd standardize logging earlier. Every Worker, Action, and n8n workflow now pushes structured JSON to a single Supabase table (`automation_logs`) with columns: `source`, `run_id`, `status`, `payload`, `error`, `created_at`. A simple cron job prunes rows older than 30 days. One dashboard query shows the health of everything.

## The Rule of Thumb

If a workflow runs <100 times/day and processes <1MB per run, you probably don't need to pay for infrastructure. The free tiers of GitHub, Cloudflare, Supabase, and Fly cover a shocking amount of real work. But you pay in operational complexity — every integration point is another place silent failures hide.

Start with one workflow. Add logging from day one. Only connect the next piece when the first one has run cleanly for two weeks.
