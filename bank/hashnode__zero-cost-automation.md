# Zero-cost automation

# Zero-Cost Automation: Building Production Workflows Without Paying for Tools

I've been automating repetitive work for six years. The first three years I spent money—Zapier plans, Make (Integromat) subscriptions, n8n cloud, custom VPS instances. The last three I've spent $0 on automation infrastructure while handling more volume than ever.

Here's how I do it, the tools I actually use, and where it breaks.

## The Stack That Costs Nothing

**GitHub Actions** — 2,000 free minutes/month on private repos, unlimited on public. I run scheduled scrapers, API syncs, database maintenance, and notification pipelines here. A typical workflow: cron trigger → Python script → commit results back to repo → push to Notion via API.

**Cloudflare Workers** — 100,000 requests/day free. I host webhook receivers, lightweight API proxies, and edge functions here. Cold starts are ~0ms. I've run a Stripe webhook handler processing 500 events/day for two years without hitting limits.

**Supabase (free tier)** — 500MB database, 1GB file storage, 2GB bandwidth. Auth, realtime, edge functions included. I use it as the state layer for everything: job queues, idempotency keys, user preferences, cached API responses.

**Temporal Cloud (free tier)** — 10,000 workflow executions/month. This replaced my custom retry logic. Durable execution means a workflow surviving a 4-hour API outage picks up where it left off. I migrated a 40-step order processing pipeline here; the free tier covers my volume.

**Resend (free tier)** — 3,000 emails/month. Transactional only, but that's what automation needs. I send failure alerts, daily digests, and approval requests.

**UptimeRobot** — 50 monitors free. I point these at my Workers endpoints and GitHub Actions workflow runs (via the Actions API) to catch silent failures.

## A Real Pipeline: Competitor Price Monitoring

Every morning at 6 AM UTC, this runs:

1. **GitHub Actions cron** triggers a Python script
2. Script reads 47 competitor URLs from a JSON file in the repo
3. **Playwright** (headless Chromium) renders each page — handles JS-heavy pricing tables
4. Extracted prices written to **Supabase** with timestamp and hash for deduplication
5. **Temporal workflow** starts: compares current vs. previous, flags changes >5%
6. If changes detected, **Resend** emails me a formatted table with diffs
7. **Cloudflare Worker** receives a webhook from my internal dashboard to trigger on-demand re-checks

Total monthly cost: $0. Runs ~1,400 executions/month. The only time I paid was when I temporarily needed 5,000 daily checks — I spun up a $5/month Hetzner VPS for two weeks, then back to free tier.

## The Hidden Costs You Pay Instead

**Time debugging environment differences.** GitHub Actions runners are Ubuntu 22.04 with specific Python/Node versions. Your local Mac runs something else. I've lost hours to `playwright install chromium` behaving differently. Solution: pin exact versions in `package.json` and `requirements.txt`, use `docker://github/actions-runner:latest` locally via `act` for testing.

**Cold start latency on Workers.** First request after ~15 minutes of inactivity adds 100-300ms. For webhooks this rarely matters. For user-facing APIs, I keep a cron pinging the endpoint every 10 minutes (counts against the 100k/day limit — I use ~3k/day for this).

**No managed observability.** I build my own: structured JSON logs to Supabase, a simple dashboard on Cloudflare Pages querying that table. No Datadog, no Sentry. When something breaks, I query `select * from logs where level='error' and created_at > now() - interval '1 hour'`.

**Rate limits are your problem.** GitHub Actions: 1,000 API requests/hour per token. Supabase: 50 req/s on free tier. Cloudflare: 100k/day. I implement exponential backoff with jitter in every external call. The Temporal workflow handles retries automatically, but I still need to respect upstream limits.

## One Honest Trade-off

**You become the platform team.**

When Zapier goes down, their engineers fix it. When your GitHub Actions workflow fails because a runner image updated and broke your Playwright binary, *you* fix it. At 2 AM. Before the 6 AM cron runs.

I accept this because:
- I control the stack completely
- No vendor can deprecate an API I depend on (looking at you, Zapier's Twitter integration)
- The skills transfer: GitHub Actions, Cloudflare, Supabase, Temporal are all industry-standard tools

But if you need "set up once, forget for three years," pay for a managed platform. The zero-cost path requires maintenance discipline.

## Getting Started This Week

1. Create a private GitHub repo called `automation-core`
2. Add a `.github/workflows/daily.yml` with a cron schedule and a simple Python step that writes to a file
3. Enable GitHub Actions, watch it run
4. Create a Supabase project, add a table, write a Python script that inserts a row
5. Deploy a Cloudflare Worker that returns "hello world" — wrangler deploy takes 30 seconds
6. Chain them: Action → Supabase → Worker webhook → Resend email

Total setup time: ~2 hours. First end-to-end run: priceless.

The next time someone suggests a $50/month tool for "just 5 zaps," send them this article. Then show them your GitHub Actions bill: $0.00.# Zero-Cost Automation: Building Production Workflows Without Paying for Tools

I've been automating repetitive work for six years. The first three years I spent money—Zapier plans, Make (Integromat) subscriptions, n8n cloud, custom VPS instances. The last three I've spent $0 on automation infrastructure while handling more volume than ever.

Here's how I do it, the tools I actually use, and where it breaks.

## The Stack That Costs Nothing

**GitHub Actions** — 2,000 free minutes/month on private repos, unlimited on public. I run scheduled scrapers, API syncs, database maintenance, and notification pipelines here. A typical workflow: cron trigger → Python script → commit results back to repo → push to
