# Zero-cost automation

# Building Reliable Automation Without Spending a Dollar on Tools

I've spent the last five years automating repetitive work across a dozen different projects. The first two years I wasted money on Zapier plans, Make (formerly Integromat) subscriptions, and various SaaS tools that promised to "connect everything." Then I hit a month where my automation costs exceeded $400 and realized I was paying for convenience I could build myself.

Here's what I use now, what it actually costs, and where it breaks.

## The Stack That Costs Zero

**GitHub Actions** — 2,000 free minutes/month on private repos, unlimited on public. I run scheduled workflows, webhook receivers, and multi-step pipelines here. A typical workflow that polls an API, transforms data, and posts to Notion takes about 45 seconds. That's roughly 2,600 runs per month before I hit the limit.

**Cloudflare Workers** — 100,000 free requests/day. I use these for HTTP endpoints that need to respond in under 50ms — webhook validators, rate limiters, simple transforms. The KV store (1 GB free) handles caching and state between runs.

**Google Apps Script** — Completely free with a Google account. 6-minute execution limit, 30-second trigger interval. Perfect for anything touching Sheets, Docs, Gmail, or Drive. I have a script that processes 3,000 rows of form responses nightly, enriches them via Hunter.io's free tier (25 requests/month), and updates a master sheet. Runs in 3 minutes 40 seconds.

**SQLite on a $5 VPS** — Okay, this one costs $5/month (Hetzner CX11). But it replaces $50+/month in managed database fees. I run cron jobs via systemd timers, store logs, and serve a simple admin dashboard with Datasette. The same VPS hosts my n8n instance (self-hosted, 1 GB RAM handles ~50 concurrent workflows).

**n8n self-hosted** — The only visual workflow builder I've found that's genuinely free when self-hosted. 400+ nodes, supports custom code nodes (JavaScript/Python), and the community nodes repository covers most obscure APIs. I migrated 12 Zapier zaps to n8n in a weekend. The learning curve is real — expect to spend 20 hours before you're productive — but you own the execution environment completely.

## A Concrete Example: Content Pipeline

Every article I publish goes through this flow:

1. **GitHub Action** (scheduled daily 6 AM UTC) checks a Notion database for items with status "Ready to Publish"
2. **Cloudflare Worker** receives the webhook, fetches the page content via Notion API, converts blocks to Markdown using a custom parser I wrote (handles callouts, toggles, synced blocks — the official SDK misses half of them)
3. **GitHub Action** creates a PR with the Markdown file, frontmatter populated from Notion properties (tags, series, canonical URL, publish date)
4. **Another Action** on merge deploys to Cloudflare Pages, pings IndexNow, updates the Notion status to "Published" with the live URL

Total monthly cost: $0. GitHub Actions uses ~400 minutes. Cloudflare Workers uses ~3,000 requests. Notion API stays well under their rate limits.

## The Honest Trade-off

**You become the DevOps team.**

When Zapier goes down, you tweet at support. When your GitHub Action fails because the `actions/checkout@v4` image changed and broke your Node version, you debug it at 11 PM. I've lost two Saturday mornings to:
- A Notion API deprecation that broke my Markdown parser (they gave 30 days notice; I missed the email)
- Cloudflare Workers KV namespace ID rotation after a dashboard redesign
- n8n updating from 0.234 to 1.0 and renaming half the node parameters

The fix is usually 15 minutes of work. But it's *your* 15 minutes, on *your* schedule.

I mitigate this with:
- **Dead man's switches**: A separate GitHub Action runs every 6 hours and alerts me (via n8n → Telegram) if the main workflow hasn't succeeded in 24 hours
- **Staging environments**: Every automation has a `staging` branch that points to test accounts. I merge to `main` only after a manual verification run
- **Runbook documentation**: A `RUNBOOK.md` in each repo with the three most likely failure modes and exact fix commands. Future me is grateful every time

## What I Still Pay For

Two things worth the money:

1. **Transactional email** (Postmark, $10/month for 10,000 emails). Self-hosting Postfix is a deliverability nightmare I've lived through twice. Not worth the $10 savings.
2. **Monitoring** (Better Uptime, free tier covers 10 monitors with 3-minute checks). I could build this with GitHub Actions + Telegram, but the dashboard and incident timeline save me context-switching during outages.

## Starting Point If You're Curious

Pick one repetitive task you do weekly. Something with:
- A clear trigger (time, webhook, file drop)
- Deterministic steps (no human judgment required)
- An existing API (Notion, Airtable, GitHub, Google Sheets, Slack)

Build it in n8n self-hosted on a $5 VPS. Use the free tier of whatever SaaS you're connecting to. Run it in parallel with your manual process for two weeks. Compare outputs.

If it works, you've saved 2 hours/week forever. If it breaks, you learned the failure modes without losing production data.

The first one takes 20 hours. The fifth takes 3. The compounding starts around automation #3 when you realize you can chain them together.---### About the Author
I build internal tools and automation systems for small teams. Previously wasted thousands on no-code platforms before learning to self-host. Currently running ~40 automated workflows across 6 projects at a combined infrastructure cost of $5/month.
