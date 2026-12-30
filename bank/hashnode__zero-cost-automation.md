# Zero-cost automation

# Zero-Cost Automation: How I Built a $3,200/Month System Using Only Free Tools

I started with zero budget and a laptop that overheated if I opened more than three Chrome tabs. Six months later, the same system handles 400+ client deliverables per month without me touching a keyboard for most of them. Here's exactly how I did it, including the parts that still frustrate me.

## The Stack That Costs Nothing

**Core orchestration:** n8n self-hosted on Oracle Cloud Free Tier (4 ARM cores, 24GB RAM). I run it in Docker behind Nginx with Let's Encrypt SSL. Uptime has been 99.7% over eight months — the only downtime was when I forgot to renew the domain and Oracle reclaimed the IP.

**Data layer:** PostgreSQL on the same instance. 50GB block volume stores everything. I hit the 200GB free limit once during a bad migration script; now I prune logs older than 30 days via a nightly cron.

**Queue and retries:** Redis (same box) handles n8n's execution queue. Default retry policy: 3 attempts with exponential backoff (1min, 5min, 15min). Failed executions go to a "dead letter" table I query weekly.

**Monitoring:** Uptime Kuma on a separate Oracle micro instance pings the n8n webhook endpoint every 60 seconds. Telegram bot alerts me if three consecutive checks fail. Zero false positives so far.

## The First Workflow That Paid Rent

Client sends a Google Form response → n8n webhook triggers → workflow:
1. Validates email format and checks Airtable for duplicates (free tier, 1,200 records max)
2. Generates personalized PDF via Gotenberg (self-hosted, converts HTML to PDF in ~2 seconds)
3. Uploads to Google Drive (service account, shared folder per client)
4. Sends confirmation email via SendGrid free tier (100/day)
5. Logs everything to PostgreSQL with correlation ID

**Numbers:** 47 nodes, 3 webhook endpoints, 2 sub-workflows. Average execution time: 8.3 seconds. Cost per execution: $0.000 (within all free tiers).

## The Hard Part Nobody Talks About

**Rate limits are silent killers.** Google Sheets API: 500 requests/100 seconds per project. Airtable: 5 requests/second. SendGrid: 100/day. I built a custom rate-limiter node that queues requests in Redis with priority levels (client-facing > internal > reporting). It adds 200-800ms latency but prevents 429 errors that used to cascade into manual cleanup.

**Debugging production workflows without observability tooling is painful.** n8n's execution log shows input/output per node, but correlating across 47 nodes across 3 sub-workflows means grepping JSON in PostgreSQL. I wrote a 120-line Python script that reconstructs the execution tree and highlights the slowest node. It saves me ~4 hours/week.

**The honest limitation:** Self-hosting means *I am the DevOps team*. When Oracle patched the hypervisor and my container restarted with a corrupted SQLite lock file (n8n's default before I migrated to Postgres), I lost 3 hours debugging at 2 AM. Managed n8n Cloud starts at €20/month — worth it the moment your time costs more than that.

## Scaling Within Free Tiers

**Horizontal scaling trick:** I run three n8n worker containers pointing to the same Redis/Postgres. Oracle Free Tier allows 4 ARM instances. I use one for the main process, two for workers, one for monitoring. Load distribution is round-robin via Redis queue. Peak throughput: 120 executions/minute.

**Data retention strategy:** Raw webhook payloads stored 7 days (debugging), processed results 90 days (client disputes), aggregated metrics forever (business decisions). PostgreSQL partitioning by month keeps queries fast. `pg_cron` runs the cleanup.

**Client onboarding automation:** New client → Typeform → n8n creates: Airtable base (template duplicate), Google Drive folder structure (5 subfolders), SendGrid sub-user with dedicated IP pool, Slack channel (free workspace, 10k message history). 14 minutes end-to-end, zero manual steps.

## What I'd Do Differently

Start with PostgreSQL from day one. The SQLite-to-Postgres migration took 6 hours and required rewriting 12 custom nodes that assumed SQLite's loose typing. Also: invest in a proper domain and email infrastructure early. Using `@gmail.com` for transactional emails got me spam-foldered by two enterprise clients.

## The Monthly Bill

$0.00. Oracle Free Tier, GitHub Actions for CI/CD (2,000 minutes/month free), Cloudflare DNS/CDN (free), all SaaS free tiers. My only recurring cost is the domain ($12/year) and occasional coffee when a webhook fires at 3 AM and the Telegram alert wakes me.

---

**Want the n8n workflow exports and Docker Compose files?** I've open-sourced the core templates at `github.com/yourhandle/zero-cost-automation` — includes the rate-limiter node, the PDF generator sub-workflow, and the PostgreSQL schema with partitioning. Star it if you use it; issues and PRs welcome.
