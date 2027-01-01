# Zero-cost automation

# Zero-Cost Automation: Building Production Workflows Without Paying for Tools

I've spent the last three years automating everything from invoice processing to social media scheduling without spending a dollar on automation platforms. No Zapier subscriptions. No n8n cloud. No Make.com bills. Here's how I do it, where it breaks, and what I'd tell my past self.

## The Stack That Costs Nothing

**Compute:** Oracle Cloud Free Tier (4 ARM Ampere cores, 24GB RAM, 200GB block storage) — always free, not a trial. I run two Always Free instances: one for the orchestration layer, one for heavy workloads.

**Orchestration:** n8n self-hosted via Docker Compose. The community edition handles 95% of what the cloud version does. I've processed 40,000+ workflow executions on a single ARM instance without hitting resource limits.

**Database:** PostgreSQL on the same instance (Docker). For lighter needs, SQLite works fine — n8n supports it natively.

**Queue/Redis:** Redis container for workflow execution queue. Adds ~50MB RAM.

**Monitoring:** Uptime Kuma (Docker) for uptime checks, n8n's built-in execution logs for debugging.

**Reverse proxy:** Caddy with automatic HTTPS via Let's Encrypt. One config file, zero maintenance.

Total monthly cost: $0. The Oracle account requires a credit card for verification but never charges if you stay in Always Free limits.

## A Real Workflow: Invoice → Notion → Slack → Gmail

This runs every weekday at 8 AM. Processes ~300 invoices/month.

**Trigger:** Cron node (0 8 * * 1-5)

**HTTP Request:** GET to my accounting API (self-hosted InvoiceNinja on the same server) with Bearer token auth. Returns JSON array of invoices with status "sent" from the last 24 hours.

**Function node (JavaScript):**
```javascript
// Filter invoices > $500, map to Notion properties
return items
  .filter(item => item.json.amount > 500)
  .map(item => ({
    json: {
      title: `Invoice ${item.json.invoice_number} - ${item.json.client_name}`,
      amount: item.json.amount,
      due_date: item.json.due_date,
      client: item.json.client_name,
      status: item.json.status,
      url: `https://invoices.mydomain.com/invoices/${item.json.id}`
    }
  }));
```

**Notion node:** Create page in "High-Value Invoices" database. Uses Notion API token (internal integration, free).

**Slack node:** Post to #finance-alerts channel. Message template includes amount, client, due date, link. Uses Slack Bot Token (free tier).

**Gmail node:** Send summary email to me and my accountant. HTML template with table. Uses OAuth2 credentials (free).

**Error handling:** Each node has "Continue On Fail" disabled. Workflow-level error trigger sends Slack DM to me with execution URL and error message.

Execution time: 12-18 seconds. Success rate: 99.2% over 14 months.

## The Hidden Costs Nobody Mentions

**Time to first working workflow:** ~6 hours for me (Docker, Caddy, n8n config, first API integration). If you've never self-hosted, budget 15-20 hours.

**Maintenance window:** 30 minutes/month average. OS updates, Docker image pulls, n8n version upgrades (breaking changes happen — v0.200+ changed webhook signatures), SSL renewal verification.

**Debugging without observability:** No distributed tracing. When a webhook fails silently, you check n8n execution logs, then Docker logs, then Caddy logs, then the upstream API logs. I've spent 3-hour sessions debugging a 502 that turned out to be Oracle's network hiccup.

**Single point of failure:** One ARM instance runs everything. If Oracle reclaims it (happened once in 3 years — 48 hours notice), everything stops. My recovery plan: daily n8n workflow export via cron to GitHub private repo, Docker Compose file in same repo. Restore time on new instance: ~45 minutes.

**No team collaboration:** n8n community edition has no RBAC, no shared workspaces, no audit logs. I'm the only editor. If you need multiple people editing workflows, this approach fails.

## When to Pay Instead

I'd pay for Zapier/Make/n8n Cloud if:
- Team > 1 person needs to edit workflows
- You need SOC2/ISO compliance (self-hosted on Oracle doesn't give you certificates)
- Workflow volume > 100k executions/month (ARM instance hits CPU limits)
- You can't afford 45-minute recovery time
- You need built-in retry logic with exponential backoff (n8n community has basic retry, but no dead-letter queue)

## The One Limitation I Accept

**No managed queue persistence.** If the n8n container restarts mid-execution (Oracle host maintenance, OOM kill, my bad deploy), in-flight workflows vanish. No resume. No replay. For my invoice workflow, this means ~2 invoices/month might not get posted to Notion/Slack until the next cron run. I catch them manually. For critical financial data, I'd architect differently — but for 90% of my automations, this loss rate is acceptable.

## Start Here This Weekend

1. Create Oracle Cloud account → provision 2x ARM Always Free instances
2. SSH in → `curl -fsSL get.docker.com | sh` → `usermod -aG docker $USER`
3. `git clone` my starter repo (Docker Compose: n8n, Postgres, Redis, Caddy, Uptime Kuma)
4. Point a subdomain to instance IP → Caddy handles HTTPS automatically
5. Access n8n at `https://auto.yourdomain.com` → set admin password
6. Build your first workflow: HTTP Request → Function → Slack

The repo structure I use:
```
.
├── docker-compose.yml
├── caddy/
│   └── Caddyfile
├── n8n/
│   ├── Dockerfile (custom: adds wait-for-it.sh for DB readiness)
│   └── .env (DB credentials, N8N_ENCRYPTION_KEY)
└── scripts/
    └── backup-workflows.sh (cron: 0 2 * * *)
```

Three years in, this stack has saved me roughly $18,000 in Zapier Team plan costs. The trade-off is mine to carry: I am the on-call engineer, the DBA, the security patcher, and the only person who knows how it works. For a solo practitioner, that's a feature. For a team, it's a liability.

Choose accordingly.
