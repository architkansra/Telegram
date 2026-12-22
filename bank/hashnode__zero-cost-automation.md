# Zero-cost automation

# Zero-Cost Automation: Building a Personal Task Pipeline Without Spending a Dollar

I've spent the last three years automating repetitive work using only free tiers, open-source tools, and a willingness to glue things together with cron jobs and webhooks. My monthly tool bill for automation: $0. Here's exactly how I built it, what breaks, and where I still do things manually.

## The Stack That Costs Nothing

**Core orchestration:** n8n self-hosted on a $5/month VPS (I cover the VPS with credits from GitHub Sponsors, but you can run it on a Raspberry Pi or old laptop). The n8n community edition has no node limits, no execution caps, and no paywalled integrations.

**API layer:** Cloudflare Workers free tier — 100,000 requests/day, 10ms CPU time per request. I use this for webhook receivers, rate-limited API proxies, and transforming payloads before they hit n8n.

**Data storage:** 
- SQLite for structured logs (one file, zero config, survives reboots)
- Google Sheets as a "database" for human-readable dashboards — 10M cells free, API access via service account
- Notion API (free personal plan) for project tracking with 1,000 block limit per workspace

**Monitoring:** Uptime Kuma on the same VPS. 20-second checks, Telegram/email alerts, status page included. Zero cost beyond the VPS.

## A Real Pipeline: Newsletter Content Aggregation

Every morning at 6:30 AM, this runs without me touching anything:

1. **RSS ingestion** — n8n's RSS Read node pulls 12 feeds (tech blogs, security advisories, competitor newsletters). Execution time: ~3 seconds.

2. **Filtering** — Function node strips anything older than 48 hours, removes items matching regex patterns like `sponsor|advertisement|promo`, keeps only items where title + description exceeds 200 characters. Drops ~60% of items.

3. **Enrichment** — HTTP Request node hits Cloudflare Worker that:
   - Fetches full article via Mercury Parser API (self-hosted on same VPS)
   - Extracts author, publish date, reading time, top image
   - Returns cleaned JSON
   - Worker caches responses for 24 hours to respect rate limits

4. **Scoring** — Another function node assigns weights: security content (3x), hands-on tutorials (2x), opinion pieces (0.5x). Top 5 items advance.

5. **Draft creation** — Google Sheets API appends rows to "Newsletter Queue" tab with columns: Title, URL, Score, Summary (first 300 chars), Image URL, Status="pending".

6. **Notification** — Telegram bot sends me a formatted message with inline keyboard: "Approve," "Reject," "Edit summary." Callback updates the sheet status.

7. **Publish trigger** — When I hit "Approve" on 3+ items, a separate workflow generates the HTML email via MJML template, sends via SendGrid free tier (100 emails/day), logs to Notion.

**Total monthly executions:** ~2,800. **n8n execution time:** ~45 minutes. **Cloudflare Worker requests:** ~3,600. All within free tiers.

## The Glue That Holds It Together

**Service accounts over OAuth.** Every Google/Notion/GitHub integration uses a service account with minimal scopes. Rotate keys quarterly via calendar reminder. No "sign in with Google" dance when tokens expire.

**Idempotency keys everywhere.** Every webhook payload includes `sha256(source_url + publish_date)`. n8n workflow checks SQLite before processing — prevents duplicate runs when RSS feeds glitch or I manually re-trigger.

**Structured logging to SQLite.** Each workflow execution writes one row: `workflow_id, execution_id, status, started_at, finished_at, items_processed, error_message`. A weekly cron exports failed runs to a "Debug" sheet. I review it Sunday mornings — takes 10 minutes.

**Version control for workflows.** n8n exports workflows as JSON. I commit them to a private Git repo. When I broke the scoring logic last month, `git diff` showed the exact function node change in 30 seconds.

## Where It Fails (The Honest Part)

**No visual debugging for async flows.** When the Cloudflare Worker times out on a 15MB article, n8n shows "Execution failed" with a generic timeout error. I have to check Worker logs in Cloudflare dashboard, correlate timestamps, guess which URL caused it. Added a "last_failed_url" column to the logs table — helps, but it's still manual correlation.

**Google Sheets API quota bites at scale.** 500 requests/100 seconds per project. My enrichment step hits this when I add a new feed with 200 historical articles. Workaround: exponential backoff in the n8n function node (max 5 retries, 2s base delay). Adds 3 minutes to large backfills. Acceptable for me, but not for real-time needs.

**No secrets rotation automation.** I manually update API keys in n8n's credential store and Cloudflare Worker environment variables. Tried writing a sync script once — spent 4 hours on edge cases (different key formats, permission scopes, rollback on failure). Not worth it for 4 services rotated quarterly.

**Self-hosted = my pager duty.** VPS disk filled up once because Uptime Kuma retained 6 months of 20-second checks. SQLite WAL file grew to 8GB. Now a monthly cron runs `sqlite3 monitoring.db "VACUUM;"` and `docker system prune -f`. If I forget, monitoring goes dark.

## What I Still Do Manually

- **Curating the final newsletter.** The pipeline gives me 5 scored candidates. I read each one, rewrite summaries in my voice, reorder for narrative flow. Takes 20 minutes. Tried auto-summarization with local LLMs — outputs were generic, lost the "why this matters" angle.

- **Handling new source onboarding.** Adding a feed means: test RSS structure, adjust date parsing regex, tune scoring weights, verify image extraction. 15 minutes per source. Not worth automating the automation.

- **Responding to reader replies.** SendGrid webhook → n8n → Telegram works, but replying requires context switching. I just check the dedicated Gmail label twice a week.

## The Numbers After 18 Months

| Metric | Value |
|--------|-------|
| Workflows in production | 14 |
| Average daily executions | 92 |
| Monthly VPS cost (covered by credits) | $0 |
| Time spent on maintenance/month | ~3 hours |
| Manual tasks eliminated | ~40 hours/month |
| Failed executions requiring intervention | 2-3/month |

## Start Small, Stay Free

Pick one repetitive task that annoys you. Build it in n8n on your laptop first — `docker
