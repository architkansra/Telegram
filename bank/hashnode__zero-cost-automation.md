# Zero-cost automation

# How I Run a Full Automation Stack for $0 a Month

I run most of the boring parts of my work on zero-cost automation. Not "free trial" automation that expires in 14 days — actual $0/month that stays $0. Over the last couple of years I've converged on a small set of tools and patterns that have survived every bill review I've done, and this is the stack I'd rebuild tomorrow if everything disappeared.

## The principle I actually use

Free tiers are not gifts. They're constraints. The mistake I made early on was treating a free tier like a budget and then being surprised when the bill arrived after I crossed the threshold "just this once." Now I design every automation so that even in a bad month — when something retries in a loop or a feed goes haywire — the hard cap on the free tier stops the bleeding before my card gets touched.

That means preferring tools with *hard* limits (runs per month, executions per day, minutes of compute) over tools with *soft* limits (credits that convert to paid overage silently).

## The stack

**1. Google Apps Script — for anything living inside Google Workspace**

Apps Script is the single most underrated free automation tool, and I say that with full awareness that it's clunky. It runs inside your Google account, reads and writes to Sheets, Docs, Gmail, Drive, and Calendar, and costs nothing. The limits are generous for real work: 6 minutes per execution, 20,000 simple triggers per day, 50,000 URL fetches per day.

I use it for:
- A daily digest that reads a Sheet of RSS items and emails me a summary.
- Auto-labeling incoming Gmail by sender domain.
- Writing form responses into a structured Sheet with deduplication.

The honest catch: the editor is a 2012-era web IDE and debugging is printf-style. I keep a `console.log` heavy mental model and test in small chunks.

**2. n8n self-hosted on a free-tier VM — for branching workflows**

n8n is open source. Self-host it on a free Oracle Cloud Always Free instance (2 ARM CPUs, 12GB RAM — genuinely enough) or a Hetzner €4 box if you want to stop thinking about it. The free tier of n8n cloud is fine for light use, but self-hosting removes every ceiling.

I use n8n for workflows with real logic: if-this-then-that chains, webhook receivers, retry logic with exponential backoff, and anything that calls multiple APIs in sequence. The visual editor is the reason I picked it over writing Python for every job.

**3. GitHub Actions — for scheduled and event-driven jobs**

Free for public repos; private repos get 2,000 minutes/month free, which is more than enough if you're not running a build farm. I use it for:

- Cron jobs that fetch data and commit results back to a repo (a poor man's database that versions itself).
- Webhook receivers via `repository_dispatch`.
- Running a Python script that would otherwise need a server.

The trick: keep jobs under a minute, use caching aggressively, and never run tests on every push if you don't need to. My typical monthly usage is around 80 minutes.

**4. Cloudflare Workers — for edge HTTP endpoints**

The free tier gives 100,000 requests per day and 10ms CPU time per request. That's a lot of webhook endpoints. I use Workers as the front door for anything that needs a public URL: receiving a Stripe webhook, a form submission, a Slack slash command. The handler does the minimum (validate, enqueue, respond 200) and pushes the heavy work to n8n or GitHub Actions.

**5. Make (Integromat) free tier — for the last 5% I can't be bothered to code**

1,000 operations per month. I use it for one-off glue between SaaS tools that don't have APIs worth writing code for. When I hit the limit, I don't upgrade — I move that scenario into n8n. The free tier is a forcing function, not a lifestyle.

## How I wire them together

The architecture that's held up:

1. **Trigger** arrives at a Cloudflare Worker (webhook) or GitHub Actions (cron).
2. Worker validates and pushes to an n8n webhook with a shared secret.
3. n8n does the logic, calls APIs, and writes results to a Google Sheet or a file in a GitHub repo.
4. On failure, n8n retries with backoff, then emails me via Gmail through Apps Script.

No database. The Sheet *is* the database for small data; the Git repo is the database for append-only logs. Both are free, both are versioned, both are readable by a human at 2am without a SQL client.

## A concrete example: the RSS digest

This is a real workflow I run daily:

- GitHub Actions cron at 06:00 UTC fetches 12 RSS feeds with a 40-line Python script.
- It deduplicates against `seen.json` committed in the same repo, appends new items, commits.
- The commit triggers a second job that POSTs the new items to an n8n webhook.
- n8n summarizes them with an LLM API call, formats an email, sends via Gmail.
- If the LLM call fails, n8n retries twice, then falls back to sending the raw links with no summary.

Total cost: $0. Total moving parts: 4. Failure mode I've actually hit: the LLM provider rate-limited me during a batch job, and the retry-plus-fallback handled it without me noticing for two days.

## The honest limitation

Free-tier automation is a false economy the moment you need reliability guarantees. Everything I described has no SLA, no support, and failure modes that are entirely your problem. When a GitHub Actions runner is slow, your cron drifts. When Cloudflare Workers has a region hiccup, your webhook drops. When Google changes an Apps Script quota, your digest silently stops.

I accept this because my automations are "nice to have" — digests, summaries, label sorting. The moment an automation becomes load-bearing (billing, customer-facing, compliance), I move it to paid infrastructure with monitoring. The free stack is for the 80% of work that's valuable but not critical. That boundary is the discipline that keeps the $0 honest.

## If you're starting from zero

Build in this order, one workflow at a time:

1. One Apps Script job you actually use daily. Get comfortable with quotas.
2. One GitHub Actions cron that commits to a repo. Learn the minutes budget.
3. One Cloudflare Worker endpoint. Learn the request shape.
4.
