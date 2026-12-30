# Zero-cost automation

# Building Reliable Automation Without Spending a Dollar

I've spent the last three years automating repetitive tasks across freelance client work, personal projects, and a small SaaS side hustle. My total software spend on automation tooling: $0. Not a freemium trial that expired. Not a "free tier" that got nerfed. Zero dollars, and the systems still run today.

Here's the stack and the patterns that actually hold up.

## The Core Principle: Own the Runtime

Every paid automation platform (Zapier, Make, n8n Cloud) sells you managed execution. You pay for reliability, monitoring, and not thinking about servers. The zero-cost path means you own the runtime. That's the trade-off: **you become the DevOps engineer**.

If a cron job fails at 3 AM, you get the alert. If a VPS runs out of disk space, you clean it up. Accept this upfront or the "free" stack will cost you more in frustration than a $29/month plan.

## My Production Stack

**Orchestration: n8n self-hosted on a $5/month VPS (Hetzner CX22)**

Wait — I said zero-cost. The VPS costs money. Here's the honest version: I run n8n on a Raspberry Pi 4 (4GB) sitting on my desk. Uptime: 99.2% over 18 months. Power draw: ~4 watts. Annual electricity: ~$4. Close enough to zero.

If you don't have hardware, GitHub Actions gives you 2,000 free minutes/month on Ubuntu runners. That's enough for 50-100 daily workflows if you keep executions under 2 minutes each.

**Queue & Retry: Redis (self-hosted) + n8n's built-in retry logic**

n8n handles exponential backoff natively. Configure 3 retries with 5/15/60 minute delays. Dead-letter webhook catches permanent failures — I pipe those to a private Discord channel via webhook. Cost: $0.

**Scheduling: systemd timers on the Pi / GitHub Actions cron**

No external cron service needed. systemd timers survive reboots. GitHub Actions cron syntax is standard POSIX.

**Secrets: SOPS + age encryption, committed to private repo**

```bash
# encrypt
sops --encrypt --age age1... secrets.yaml > secrets.enc.yaml

# decrypt at runtime
sops --decrypt secrets.enc.yaml | n8n import:credentials --input=-
```

No Vault, no AWS Secrets Manager, no monthly fee.

## Three Patterns That Cover 80% of My Workflows

### 1. Webhook Ingestion → Transform → API Post

**Use case:** Form submissions, Stripe events, GitHub webhooks, Shopify orders.

```mermaid
Webhook URL (n8n) 
  → Validate HMAC signature (Function node)
  → Transform to canonical schema (Set node)
  → HTTP Request to target API (with auth header from secrets)
  → Respond 200 OK / 400 with error details
```

**Concrete example:** A client's Typeform → Airtable sync. 12 fields, conditional logic on 3. Runs ~200x/month. Zero failures in 14 months.

**The trick:** Always validate the webhook signature in the first node. Reject invalid payloads before they hit your logic. Saves you from debugging poisoned data later.

### 2. Scheduled Poll → Diff → Act on Changes

**Use case:** RSS feeds, API listings, Google Sheets rows, Notion databases.

```mermaid
Cron (every 15 min)
  → HTTP Request (with If-Modified-Since / ETag headers)
  → Compare response hash to stored hash (Redis key: `last_hash:{workflow_id}`)
  → If changed: process each new item in Loop Over Items
  → Update stored hash
```

**Real numbers:** Polling a partner's REST API for new leads. 500 records, 15-min interval. 2,880 requests/day. Runs on GitHub Actions free tier (2 min per run = 96 min/day). Well under the 2,000 min limit.

**Limitation:** Polling is inherently laggy. If you need sub-minute latency, you need webhooks — which means the source must support them.

### 3. Human-in-the-Loop Approval Gates

**Use case:** Publishing content, sending invoices, deploying to prod.

```mermaid
Trigger (webhook or schedule)
  → Prepare payload
  → Send approval request (Discord/Slack/email with buttons)
  → Wait for webhook callback (n8n Wait node, 24hr timeout)
  → If approved: execute action
  → If rejected/timeout: notify requester
```

I use Discord interactions (buttons) because the webhook callback is native. Slack requires an App install. Email requires a reply-to parser. Discord: create a webhook URL, post message with components, handle `interaction` callback. Done.

## The One Honest Limitation

**Observability is manual.**

Paid platforms give you dashboards, execution history search, alerting, retry UI. With n8n self-hosted + GitHub Actions:

- Execution logs live in container stdout / GitHub Actions logs
- No cross-workflow search (I grep log files)
- No built-in alerting (I wrote a 40-line Python script that tails logs and POSTs to Discord on ERROR)
- Debugging a failed run from 3 weeks ago means downloading artifacts or scrolling container logs

If you need compliance-grade audit trails or non-technical stakeholders debugging runs, pay for the managed version. The $0 stack assumes *you* are the only one reading logs.

## Getting Started This Weekend

1. **Provision runtime:** Raspberry Pi (any 4GB+ model) + Ubuntu Server 22.04 LTS, or GitHub repo + Actions enabled
2. **Install n8n:** `docker run -d --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n n8nio/n8n`
3. **Add reverse proxy:** Caddy (auto HTTPS via Let's Encrypt) — `caddy reverse_proxy localhost:5678`
4. **Create first workflow:** Webhook → Set (transform) → HTTP Request → Respond
5. **Add secrets:** `echo 'API_KEY=sk_live_...' | sops --encrypt --age age1... > secrets.enc.yaml`
6. **Set up monitoring:** `watchtower` for container updates, `logrotate` for disk, Uptime Kuma (self-hosted) for endpoint health

Total time to first working webhook
