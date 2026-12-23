# Zero-cost automation

# Zero-Cost Automation: Building Workflows Without Spending a Dollar

I've spent the last three years automating repetitive tasks across freelance projects, side hustles, and client work—all without paying for a single SaaS subscription. The tooling landscape has matured enough that you can stitch together production-grade automation using only free tiers, open-source software, and a little patience.

Here's what actually works, where the friction lives, and the one trade-off nobody mentions in the "free automation" tutorials.

---

## The Stack That Costs Nothing

### n8n (Self-Hosted)
This is the backbone. The cloud version starts at €20/month, but the self-hosted edition is free forever with no node limits. I run it on a $5/month DigitalOcean droplet (okay, that's not zero—but you can run it locally on an always-on machine, a Raspberry Pi, or even a free Oracle Cloud ARM instance with 24GB RAM).

**What I use it for:**
- Webhook ingestion from Stripe, GitHub, and Typeform
- Data transformation between APIs that don't speak the same schema
- Scheduled jobs that pull CSVs from SFTP, clean them, and push to Postgres
- Multi-step approval flows with Slack interactive messages

**Node count in my main instance:** 347 across 23 active workflows. Zero licensing cost.

### PostgreSQL (Free Tier Everywhere)
Supabase, Neon, Railway, Render—all offer generous free Postgres tiers. I use Supabase's 500MB free tier for a client's lead enrichment pipeline: 12,000 rows, daily refresh, zero cost.

### Redis (Free Tier)
Railway and Render both give you 25-30MB free. Enough for rate-limiting queues, caching API responses, and n8n's own execution queue when you enable `EXECUTIONS_MODE=queue`.

### GitHub Actions
2,000 free minutes/month on private repos. I use it for:
- Nightly schema drift detection (pg_dump → diff → alert)
- Dependency updates via Dependabot auto-merge rules
- Deploying n8n workflow JSON changes via API

### Cloudflare Workers
100,000 requests/day free. I host:
- A webhook validator that strips PII before forwarding to n8n
- An OAuth token refresher for Google Sheets API (runs every 55 minutes)
- A lightweight image optimizer for a client's CMS upload flow

---

## A Real Workflow: Invoice → Notion → Slack → Accounting

**Trigger:** Stripe `invoice.payment_succeeded` webhook → Cloudflare Worker (validates signature, removes `customer.email`, `customer.phone`) → n8n webhook node.

**n8n flow:**
1. **HTTP Request** to Stripe API: expand `customer`, `subscription`, `lines.data.price.product`
2. **Function node** (JavaScript): normalize line items, calculate tax breakdown, format dates to ISO
3. **Notion node**: create page in "Invoices" database with 14 properties (amount, currency, customer name, plan, period start/end, tax rate, etc.)
4. **Slack node**: post to `#finance` channel with blocks—invoice link, amount, customer, "View in Notion" button
5. **Postgres node**: upsert into `invoices` table for downstream reporting
6. **IF node**: if amount > $500, send DM to accountant via Slack with "Review required" button

**Execution time:** 1.2 seconds median. **Failure rate:** <0.3% (mostly Stripe API timeouts, handled by n8n's built-in retry with exponential backoff).

---

## The Hidden Costs Nobody Talks About

### 1. Debugging Is Manual
No Datadog, no Sentry free tier that covers custom n8n nodes. When a workflow fails at 3 AM, you're reading execution logs in the n8n UI, correlating timestamps with Cloudflare Worker logs, and grepping PostgreSQL `pg_log`. I've spent 40+ hours building a custom log aggregator that ships n8n execution data to a Loki instance on the same $5 droplet. Worth it? Yes. Free? Only if you don't value your time.

### 2. Rate Limits Are Your Problem
Stripe: 100 read requests/second. Google Sheets: 60 writes/minute. Notion: 3 requests/second. n8n's built-in rate limiting helps, but you'll still hit 429s during bursts. I wrote a generic "rate limit wrapper" function node that implements token bucket with Redis-backed state. It's 80 lines of JavaScript I copy into every workflow that touches external APIs.

### 3. Version Control for Workflows Is Painful
n8n stores workflows in its database. You *can* export JSON, but diffing two 2,000-line workflow JSON files is miserable. My solution: a GitHub Action that runs nightly, exports all workflows via n8n CLI (`n8n export:workflow --all --output=workflows/`), commits changes, and opens a PR if anything changed. Review happens in GitHub. Deploy happens via another Action that calls `n8n import:workflow --input=workflows/`. It works, but it's a custom pipeline you build once and maintain forever.

### 4. No Managed Secrets Rotation
n8n has a credentials system, but rotating a Stripe secret key means: update in n8n UI → test every workflow using it → hope you didn't miss one. I store all secrets in 1Password (free tier for personal use), use the CLI (`op read op://vault/item/field`) in a deploy script that writes to n8n's credential API. One rotation = one command. But you have to build that script.

---

## The One Honest Trade-Off

**You trade money for operational maturity.**

Paid tools (Zapier, Make, Tray.io) give you: managed infrastructure, built-in observability, support SLAs, automatic retries with dead-letter queues, visual debugging, and "it just works" reliability. You pay $500–$5,000/month for the luxury of not thinking about the plumbing.

With zero-cost automation, **you become the platform team.** You own uptime, logs, backups, security patches, capacity planning, and incident response. For a solo founder or small team, that's often the right trade—you have more time than money. But don't fool yourself into thinking it's "free." It's paid in engineering hours.

---

## Starter Kit: Clone This Tomorrow

If you want a running start, here's my bootstrap repo structure:

```
zero-cost-automation
