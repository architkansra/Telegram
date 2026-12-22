# Zero-cost automation

# Zero-Cost Automation: Building Production Workflows Without Paying for Tools

I've spent the last three years automating everything from invoice processing to social media scheduling without spending a dollar on automation platforms. No Zapier subscriptions. No Make (formerly Integromat) bills. No n8n cloud hosting fees. The stack runs on infrastructure I already pay for—servers, databases, and GitHub Actions minutes—and it handles roughly 12,000 task executions per month across my projects.

Here's the actual architecture, the tools that earned their keep, and the one trade-off that still costs me time.

## The Core Principle: Compute You Already Own

Every developer pays for compute somewhere. A $5 DigitalOcean droplet. A Railway hobby project. GitHub Actions' 2,000 free monthly minutes. Vercel's generous free tier. Cloudflare Workers' 100,000 daily requests. The trick is recognizing these as automation runtime, not just hosting.

My primary automation engine is a single $6/month Hetzner CX22 (2 vCPU, 4 GB RAM, 40 GB SSD) running Docker. It hosts:
- **n8n** (self-hosted, community edition) for visual workflows
- **PostgreSQL** for state, queues, and logging
- **Redis** for rate limiting and ephemeral locks
- **Caddy** for TLS termination and reverse proxy

Total monthly cost: $6. The same droplet serves my personal site, a few client staging environments, and a Prometheus/Grafana stack. Automation is a passenger, not the driver.

## Workflow Categories That Actually Run Free

### 1. Event-Driven Webhook Handlers (GitHub Actions)

GitHub Actions isn't just for CI/CD. The `workflow_dispatch` and `repository_dispatch` triggers let you invoke workflows from anywhere—cron, external webhooks, API calls.

**Concrete example:** A client's Stripe webhook hits a GitHub Actions workflow via `repository_dispatch`. The workflow:
1. Validates the signature using a secret stored in GitHub Environments
2. Looks up the customer in Supabase (free tier)
3. Generates a license key using a small Go binary compiled in the workflow
4. Emails the key via Resend's free tier (3,000 emails/month)
5. Logs the event to a Google Sheet via service account

Runtime: ~45 seconds. Cost: $0. Monthly volume: ~200 executions. Well under the 2,000-minute limit.

**The pattern:** Keep workflows stateless. Pass all context via the dispatch payload. Use `actions/cache` for dependency layers (Go modules, npm packages) to shave 15-20 seconds per run.

### 2. Scheduled Batch Jobs (Systemd Timers + Docker)

Cron is free. Systemd timers are free. Docker makes them portable.

On that Hetzner box, I run a nightly job that:
- Pulls analytics from Plausible's API (self-hosted on the same box)
- Aggregates into daily rollups in PostgreSQL
- Generates a static HTML report via a Jinja2 template
- Commits the report to a private GitHub repo (GitHub Pages serves it)

The Docker image is 47 MB (Alpine + Python + psycopg2 + requests). The systemd timer unit:

```ini
[Unit]
Description=Daily Analytics Rollup
After=network-online.target docker.service
Requires=docker.service

[Timer]
OnCalendar=daily
Persistent=true
RandomizedDelaySec=15m

[Install]
WantedBy=timers.target
```

No external scheduler. No $29/month cron service. The `RandomizedDelaySec` prevents thundering herd if I ever scale to multiple boxes.

### 3. Long-Running Workers (n8n Self-Hosted)

n8n's community edition has no execution limits. No "2,000 executions/month" ceiling. No "5 active workflows" cap. The only constraint is your hardware.

I run three persistent workflows:
- **RSS → Mastodon/Bluesky/LinkedIn:** Polls 12 feeds every 30 minutes, deduplicates via Redis SETNX, formats per-platform, posts via OAuth tokens stored in n8n credentials. ~180 posts/month.
- **Invoice → Notion → PDF → Email:** Watches a shared Google Drive folder (service account), extracts line items with pdfplumber, creates Notion database entries, generates a branded PDF with WeasyPrint, emails via SMTP. ~40 invoices/month.
- **GitHub Release → Changelog → Discord:** Triggers on `release` webhook, fetches merged PRs since last tag, categorizes by label, posts formatted embed. Zero manual changelog maintenance.

n8n's SQLite default is fine for low volume. I switched to PostgreSQL after hitting "database is locked" errors around 500 executions/day. The migration took 20 minutes: export workflows, change `DB_TYPE=postgresdb`, import.

## The Glue: Lightweight Custom Code

Visual builders hit walls. Complex transforms, retry logic with exponential backoff, idempotency keys—these belong in code. I keep a small library of single-purpose CLIs in a private GitHub repo, each compiled to a static binary via GoReleaser (free for public, self-hosted for private via GitHub Actions).

**Examples:**
- `stripe-idempotent-charge` — wraps Stripe's idempotency keys, exits 0/1 for workflow consumption
- `notion-batch-upsert` — batches 100 records per request, handles rate limits automatically
- `pdf-extract-lineitems` — the pdfplumber wrapper mentioned above

Each binary is ~3 MB. They live in `/usr/local/bin` on the Hetzner box and are callable from n8n's Execute Command node or GitHub Actions steps.

**Version pinning:** Every workflow references a specific binary version (`pdf-extract-lineitems@v1.3.0`). Upgrades are deliberate, not implicit.

## Secrets Management Without Vault

HashiCorp Vault is overkill for a solo operation. My hierarchy:

1. **GitHub Environments** — for CI/CD secrets (API keys, tokens). Scoped per repository. Audit log included.
2. **n8n Credentials** — encrypted at rest via `N8N_ENCRYPTION_KEY` (set once on deploy). Supports OAuth2 refresh automatically.
3. **`.env` file on the VPS** — for infrastructure secrets (DB passwords, Redis auth). Deployed via Ansible vault (free, agentless). One file, 30 lines, backed up to a private Gist.

Rotation schedule:
