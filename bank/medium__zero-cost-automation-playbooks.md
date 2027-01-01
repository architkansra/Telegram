# Zero-cost automation playbooks

# Zero-Cost Automation Playbooks: What Actually Works After 47 Failed Attempts

I spent three years paying for Zapier, Make, and n8n cloud before realizing I could run the same workflows for $0/month. The turning point wasn't a budget cut — it was a Saturday where my n8n cloud instance hit its execution limit halfway through a client migration, and I had to rebuild everything locally in four hours.

Here's what actually works, what breaks, and the specific playbooks I use in production.

---

## The Stack That Costs Nothing

**Infrastructure:** A $5/month VPS (Hetzner CX22, 2 vCPU, 4GB RAM) runs everything. That's the only recurring cost. If you already have a server for something else, the marginal cost is zero.

**Core tools:**
- **n8n self-hosted** (Docker, SQLite backend) — handles 90% of workflows
- **PostgreSQL** (same VPS) — for workflows needing relational data
- **Redis** (same VPS) — queue management, rate limiting
- **Caddy** — reverse proxy with automatic HTTPS
- **Watchtower** — auto-updates containers

**Total resource usage:** ~1.2GB RAM, ~15% CPU on average. Plenty of headroom.

---

## Playbook 1: Form Submissions → Airtable → Slack → Email (The Breadwinner)

This single workflow replaced a $29/mo Typeform + Zapier + Airtable stack for a client.

**Trigger:** n8n webhook endpoint (Caddy handles SSL, rate limits at 10 req/sec)

**Flow:**
1. **Validate payload** — Function node checks required fields, strips HTML, normalizes phone numbers with `libphonenumber-js`
2. **Dedupe** — Redis SET with 24hr TTL on `email+form_id` prevents double-submits from impatient users
3. **Airtable upsert** — HTTP Request node to Airtable API (personal access token, not OAuth — simpler, no refresh logic)
4. **Enrich** — Clearbit free tier (100 req/mo) for company size/industry if email domain isn't gmail/yahoo/outlook
5. **Route** — Switch node: enterprise leads (>200 employees) → immediate Slack DM to sales; SMB → daily digest
6. **Confirm** — SendGrid free tier (100 emails/day) sends auto-reply with Calendly link

**Execution time:** 1.2s average. **Reliability:** 99.7% over 14 months. **Maintenance:** 30 minutes/month (mostly Airtable schema changes).

**The trade-off:** No built-in retry UI. When Airtable API errors (happens ~2x/month), I SSH in, check `docker logs n8n`, and manually re-execute from the failed node. Takes 90 seconds. Worth it for $0 licensing.

---

## Playbook 2: Stripe Webhooks → PostgreSQL → Internal Dashboard

Client needed real-time revenue tracking without paying for ChartMogul or Baremetrics.

**Setup:**
- Stripe webhook endpoint in n8n (verified with `stripe-node` signature check in Function node)
- Upserts into `transactions` table: `id`, `customer_id`, `amount_cents`, `currency`, `status`, `metadata`, `created_at`
- Materialized view refreshes every 5 minutes via `pg_cron` for MRR, churn, LTV calculations
- Grafana (same VPS) reads the view — dashboards load in <200ms

**Why not n8n's built-in DB?** SQLite locks under concurrent webhook bursts. PostgreSQL handles 50+ concurrent writes without breaking a sweat.

**Limitation:** No historical backfill UI. When we added `metadata.plan_type` last quarter, I wrote a one-off Python script to backfill 18,000 records from Stripe's API. Took 45 minutes. Plan for this.

---

## Playbook 3: Content Pipeline — RSS → AI Summary → Notion → Social Queue

My own content workflow. Zero external API costs.

**Sources:** 47 RSS feeds (tech blogs, competitor newsletters, Reddit searches via RSSHub)

**Flow:**
1. **Fetch** — HTTP Request node every 30 min, `If` node filters by publish date > last run
2. **Extract** — Function node pulls full text via `readability` npm package (runs in n8n's Node.js environment)
3. **Summarize** — Local Ollama instance (llama3.1:8b, 4.7GB RAM) generates 3-bullet summary + 1-sentence "why this matters"
4. **Score** — Heuristic: keyword match against my interest list + source credibility weight → 0-100 score
5. **Store** — Notion API creates page in "Inbox" database with summary, link, score, tags
6. **Queue** — Items >70 score → Buffer free tier (10 posts/mo per channel) via HTTP Request

**Honest limitation:** Ollama hallucinates ~3% of summaries. I catch it during weekly review (15 min). Could add a second-pass verification prompt, but that doubles inference time. Acceptable error rate for personal use.

---

## Playbook 4: Server Health → Telegram → Auto-Remediate

Because 3am pages are for people who don't automate.

**Monitors (all Function nodes, no external deps):**
- Disk usage >85% → `df -h` parsing
- Docker container restarts >3 in 10min → `docker events` stream
- SSL cert expiry <14 days → `openssl x509 -checkend`
- n8n workflow error rate >5% in 1hr → internal API call

**Actions:**
- Disk: `docker system prune -af --volumes` + `journalctl --vacuum-time=7d`
- Container restart: `docker restart <name>` (max 2 auto-restarts/hr per container)
- SSL: triggers certbot renewal via HTTP Request to Caddy admin API
- n8n errors: posts to Telegram with "Re-execute last 5 failed" button (callback query triggers n8n API)

**Result:** Zero 3am wakeups in 11 months. One false positive: log rotation filled `/var/log` before `journalctl` vacuum ran. Added explicit `logrotate` config. Fixed.

---

## The Hidden Costs Nobody Mentions

**Time to first working workflow:** ~4 hours (VPS setup, Docker Compose, Caddy, n8n config, first webhook test)

**Ongoing maintenance:** 2-3 hours/month
