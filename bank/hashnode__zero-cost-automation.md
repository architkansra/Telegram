# Zero-cost automation

# Zero-Cost Automation: The Stack I Actually Run for Free

I spent the first year of my automation habit paying for tools I barely used. Zapier at $20/month, Make at $9/month, a hosted database at $15/month. The bills looked small individually. Together they were $600/year for workflows that ran maybe a few hundred executions a month.

Then I forced myself to rebuild everything on free tiers and self-hosted pieces. It took two weekends. The result runs to this day with zero monthly cost. Here is the exact stack, what each piece does, and where the real friction is.

## The core pattern

Every zero-cost automation follows the same shape:

1. A trigger (schedule, webhook, or RSS feed)
2. A transformation (usually a small script or a free-tier node)
3. An output (email, file, API call, database row)

The trick is picking pieces whose free limits line up. You are not trying to avoid paying forever. You are trying to avoid paying until the workflow proves it deserves a budget.

## The stack

**Trigger: GitHub Actions cron.** GitHub gives 2,000 free minutes per month on private repos, unlimited on public ones. A cron workflow that wakes up every six hours and runs a Python script costs almost nothing in minutes. I use it for scraping, feed polling, and scheduled reports. The YAML is about fifteen lines. One catch: minimum cron interval is five minutes, and scheduled runs can be delayed by a few minutes during high load. For anything time-critical, use a webhook instead.

**Transformation: Python in a single file.** No framework. `requests`, `beautifulsoup4`, `pandas` if needed, all installable in the workflow step with `pip install`. I keep each automation in its own repo with one `main.py`. When something breaks, the failure email from GitHub Actions points at a specific line. Debugging a 200-line script is faster than debugging a 40-node visual workflow.

**Storage: Google Sheets via the Sheets API.** Free, 60 requests per minute per project, enough for small-to-medium data. I treat one sheet as one table. Each automation writes rows with a timestamp column and a status column. Querying is ugly but works with `gspread` or raw HTTP. When a sheet hits roughly 50,000 rows, I archive it and start a new one. That has happened twice in two years.

**Secrets: GitHub Encrypted Secrets.** API keys, OAuth tokens, SMTP credentials. Free, injected as environment variables at runtime. Never in the code. I rotate them about once a quarter, mostly because I forget and then remember.

**Output email: Gmail SMTP with an app password.** Free for low volume, roughly 500 emails per day on a personal account, 2,000 per day on Google Workspace. For newsletters or larger sends, I switch to a free tier of a transactional email service. For personal alerts and small digests, Gmail SMTP is fine.

**Webhooks in: Cloudflare Workers free tier.** 100,000 requests per day, enough for most trigger traffic. I use a Worker as a thin router that validates a shared secret and forwards the payload to a GitHub Actions workflow dispatch or directly to an API. It also handles the one case where I need a real-time response, like acknowledging a Stripe webhook.

**Files and artifacts: GitHub repo itself.** Generated CSVs, reports, and logs commit back to the repo on each run. GitHub gives unlimited storage for reasonable use. I prune old artifacts with a weekly cleanup job that deletes files older than thirty days.

## A concrete example

One workflow I run: every morning at 06:00 UTC, a GitHub Actions job fetches three RSS feeds, deduplicates against a Google Sheet of seen URLs, summarizes new items with a free-tier LLM API, and emails me a digest. Total cost: zero. Total runtime: about ninety seconds. If the LLM API hits its daily limit, the script skips summarization and sends raw titles with links. The digest is still useful, just less polished.

## Where the free stack breaks

This is the honest part. Free tiers have four failure modes I hit regularly:

**Rate limits during backfill.** If I need to process a backlog, the free tiers fall over. A Google Sheets write limit of 60 per minute means a 10,000-row backfill takes almost three hours. I handle this by running backfills locally with a paid API key, or by splitting across days.

**Cold starts and delays.** GitHub Actions scheduled runs are not precise. A job set for 06:00 might start at 06:07. For a morning digest that does not matter. For an alert that needs to fire within a minute of an event, it does. Those workflows use webhooks, not cron.

**Silent failures.** Free tiers often fail without clear errors. A Gmail SMTP call that returns a 421 with no retry guidance, a Sheets API 429 with a generic message. I add explicit error handling and a fallback notification to a second channel. If the digest email fails, the script posts a one-line summary to a Telegram bot, which has a generous free tier and is the most reliable delivery I have found.

**Maintenance burden.** Self-hosted means I am the on-call engineer. When GitHub changes a runner image, or an API deprecates a field, the workflow breaks and I fix it. Roughly two hours a month of maintenance across all automations. That is the real cost of zero cost.

## When I pay

I pay for three things and only three: a domain for webhooks, a small VPS when I need a long-running process (rare, most things fit in cron), and a paid tier of an LLM API when a workflow depends on reliable model access. Everything else stays free until it earns its keep.

The
