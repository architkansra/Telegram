# Zero-cost automation

# Building Production Automation Without Spending a Dollar on Tools

I've run a consulting business for six years. For the first three, I paid for Zapier, Make, and a dozen SaaS subscriptions that promised to "save me hours." They did save time—but they also cost $400-600 monthly. When a client project dried up, those subscriptions became painful fixed costs.

I started rebuilding the same workflows using only free tiers, open-source tools, and code I could maintain myself. Today my automation stack costs $0 in tooling subscriptions. Here's exactly how I did it, what broke, and what I'd do differently.

## The Stack That Costs Nothing

**n8n (self-hosted)** — This replaced Zapier and Make entirely. I run it on a $5/month DigitalOcean droplet (that's infrastructure, not a tool subscription). The free community edition handles 10,000+ executions monthly without issues. I've built 47 workflows: form submissions to Airtable, Stripe webhooks to Notion, scheduled database cleanups, Slack alerts for failed jobs.

**PostgreSQL + pg_cron** — Replaced Airtable for structured data. A single $5 droplet runs Postgres with pg_cron extension for scheduled jobs. No row limits, no API rate limits, full SQL power. I use it for lead scoring, invoice tracking, and a content calendar that feeds my static site generator.

**GitHub Actions** — Free for public repos, 2,000 minutes/month for private. I run: weekly dependency audits, automated screenshot testing for client sites, a daily script that checks 40+ SSL certificates and posts failures to a private Discord channel. The YAML learning curve is real but one-time.

**Cloudflare Workers (free tier)** — 100,000 requests/day. I use this for: a URL shortener with analytics, a webhook receiver that validates Stripe signatures before forwarding to n8n, and an image optimization proxy for client sites. Cold starts are ~50ms—fast enough for everything I throw at it.

**Uptime Kuma (self-hosted)** — Runs on the same $5 droplet as n8n. Monitors 30+ endpoints, sends Telegram alerts when things go down. Replaces UptimeRobot's paid plan entirely.

## A Real Workflow: Client Invoice → Notion → Slack → Accounting

Here's one that runs weekly for three clients:

1. **Trigger**: GitHub Actions cron (`0 9 * * 1`) runs a Python script
2. **Fetch**: Script pulls unpaid invoices from each client's Stripe account via API
3. **Transform**: Calculates aging buckets (0-30, 31-60, 60+ days), formats for Notion
4. **Sync**: Upserts to Notion database via API (handles duplicates via invoice ID)
5. **Alert**: Posts summary to #billing Slack channel with clickable Notion links
6. **Archive**: Commits CSV snapshot to private GitHub repo for audit trail

Total moving parts: 1 GitHub Action, 1 Python script (180 lines), 1 Notion integration, 1 Slack webhook. Zero monthly tool cost. Runs reliably for 14 months.

## The Honest Trade-off

**You become the vendor.**

When Zapier breaks, you tweet at support. When your n8n workflow fails at 2 AM because the droplet ran out of memory, *you* SSH in, check logs, restart the service, and maybe add a memory limit to the Docker compose file. I've spent ~40 hours in the last year on infrastructure maintenance: OS updates, Docker version conflicts, SSL renewals, debugging a pg_cron job that silently stopped running.

That's 40 hours I didn't spend on client work. At my rate, that's $6,000+ in opportunity cost—far more than the $5,000 I saved in subscriptions.

But: I now own every layer. No vendor can deprecate an API I depend on, raise prices 3x, or lock my data behind an export fee. When a client needs a weird custom integration (last month: "push Shopify orders to a Google Sheet *and* trigger a label printer via OctoPrint"), I build it in n8n in 30 minutes. No "wait for Zapier to add support."

## What I'd Do Differently

Start with **one** self-hosted tool, not five. I migrated everything at once and spent two weeks debugging interactions. Pick the highest-leverage workflow (for me: Stripe → Notion), move it to n8n on a droplet, run it in parallel with Zapier for two weeks, then cut over. Repeat.

Also: budget for a managed database sooner. I self-hosted Postgres for 18 months. One `pg_upgrade` gone wrong cost me a Saturday and partial data loss (recovered from GitHub Actions artifacts, but still). A $15/month managed Postgres on Railway or Neon eliminates that entire failure mode.

## The Litmus Test

If you answer yes to all three, zero-cost automation makes sense:

1. You have Linux/Docker comfort (or willingness to learn via breaking things)
2. Your workflows are stable—requirements change monthly, not weekly
3. You'd rather spend 40 hours/year on infrastructure than $5,000/year on subscriptions

If any answer is no, pay for the tools. The math only works when your time is cheaper than the subscriptions—or when you value ownership enough to accept the maintenance tax.
