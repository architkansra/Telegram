# Zero-cost automation

# Zero-Cost Automation: Building Production Workflows Without Paying for Tools

I've spent the last three years automating everything from invoice processing to content distribution without spending a dollar on automation platforms. No Zapier subscriptions. No Make.com bills. No n8n cloud hosting fees. Here's how I do it.

## The Stack That Costs Nothing

**GitHub Actions** — 2,000 free minutes/month on private repos, unlimited on public. That's roughly 33 hours of compute monthly. I run 47 workflows across personal and client projects and have never hit the limit.

**Cloudflare Workers** — 100,000 free requests/day. I use these for webhook endpoints, API proxies, and scheduled jobs. The KV store gives me 1 GB free for state persistence.

**Supabase** — Free tier includes 500 MB database, 1 GB file storage, 2 million auth users. I treat it as my automation backend: queues, logs, configuration, secrets.

**Cron-job.org** — Free tier allows 60-minute intervals. Good enough for most polling needs. For sub-minute precision, I use GitHub Actions scheduled workflows.

**Discord/Slack webhooks** — Free notification channels. I pipe all alerts here instead of paying for PagerDuty or Opsgenie.

## A Real Workflow: Invoice → Notion → Email → Archive

Every Friday, a GitHub Action triggers. It hits my Gmail API (OAuth token stored in Supabase), searches for PDF attachments from specific senders, extracts text with `pdf-parse`, uses a local LLM (Ollama running on a $6/month VPS — okay, *that* costs money, but the automation layer doesn't) to classify and extract line items, writes structured data to Notion via API, sends a summary email via Resend (3,000 emails/month free), then moves the Gmail thread to a "Processed" label.

Total monthly cost for the automation layer: $0. The VPS runs other things too.

### The GitHub Action (simplified)

```yaml
name: Process Invoices
on:
  schedule:
    - cron: '0 6 * * 5'  # 6 AM Fridays
jobs:
  process:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: '20' }
      - run: npm ci
      - run: node process-invoices.js
        env:
          GMAIL_REFRESH_TOKEN: ${{ secrets.GMAIL_REFRESH_TOKEN }}
          NOTION_TOKEN: ${{ secrets.NOTION_TOKEN }}
          RESEND_API_KEY: ${{ secrets.RESEND_API_KEY }}
          SUPABASE_URL: ${{ secrets.SUPABASE_URL }}
          SUPABASE_KEY: ${{ secrets.SUPABASE_KEY }}
```

The actual script is 180 lines. Most of it is error handling — retries with exponential backoff, idempotency keys in Supabase so re-runs don't duplicate Notion pages, structured logging so I can debug from the Actions UI.

## Handling State Without a Database Bill

Supabase covers most needs. But sometimes I need lighter weight: a simple key-value store for "last processed timestamp" or "cursor position."

**GitHub Gists** work surprisingly well. Authenticated API calls to `gist.github.com` let me read/write JSON blobs. Rate limit is 5,000 requests/hour — plenty for automation metadata. I store cursors, feature flags, and small config objects here.

**Cloudflare KV** is better for high-frequency reads. Workers read KV for free (within the 100k requests/day). I use it for rate-limit counters and webhook deduplication keys.

## The Limitation No One Talks About

**Debugging distributed zero-cost systems is painful.**

When a Zapier workflow fails, you click a button, see the exact input/output at each step, and replay from any point. With my stack: GitHub Actions logs show the runner output. Cloudflare Workers logs are in a different dashboard. Supabase logs are in a third. Discord notifications show the final alert. Correlating a failure across four UIs takes 10x longer than a paid platform.

I mitigate this by:
- Structured JSON logging everywhere (`{level, timestamp, workflow, step, data}`)
- A correlation ID passed through every step (UUID generated at workflow start)
- A simple log aggregation script that pulls from all sources via API and merges by correlation ID

But it's still not "click to replay." That's the trade-off: zero dollars, higher cognitive load when things break.

## Patterns Worth Stealing

**Webhook → Queue → Worker** — Cloudflare Worker receives webhook, validates signature, writes to Supabase queue table, returns 202 immediately. GitHub Action (or scheduled Worker) polls queue, processes, marks complete. Decouples ingestion from processing. Handles bursts without timeouts.

**Secrets rotation without downtime** — Store secrets in Supabase with `valid_from`/`valid_until` columns. Workers fetch current secret on each run. Rotate by inserting new row with future `valid_from`. Old secrets expire automatically. No redeploys.

**Feature flags for free** — Single row in Supabase: `{"enable_new_parser": true, "max_retries": 3}`. Workers fetch on startup. Flip flags instantly without code changes.

**Local-first development** — `act` runs GitHub Actions locally. `wrangler dev` runs Cloudflare Workers locally. `supabase start` runs the stack locally. Full integration testing on my laptop before pushing.

## When to Actually Pay

I pay for things when the cost of *my time* exceeds the tool cost:
- **Ollama on a VPS** ($6/mo) — Local LLMs need GPU. My laptop isn't a server.
- **Domain names** — Can't automate DNS for free domains reliably.
- **Resend Pro** ($20/mo) — When email volume exceeds 3,000/month or I need dedicated IPs.
- **Monitoring** — UptimeRobot free tier only checks every 5 minutes. For critical endpoints, I pay for 1-minute checks.

Everything else stays free. The automation layer itself — orchestration, scheduling, queueing, notifications, storage — costs zero.

## Start Small

Pick one repetitive manual task. Build it with GitHub Actions + a free API (GitHub, Notion, Gmail, Discord). Run it for a month. If it saves you 30 minutes/week, that's 2 hours/month. At any reasonable hourly rate, the ROI is infinite because the denominator is zero.

Then build the next one. And the next. Three years later you have 47 workflows, zero subscription fatigue, and a system you actually understand because you wrote every
