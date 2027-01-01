# Zero-cost automation

# Zero-Cost Automation: Building Workflows Without Spending a Dime

I've automated roughly 40 hours of repetitive work per month across my projects without paying for a single SaaS subscription. The trick isn't finding free tiers — it's stitching together tools that are genuinely free forever, not just free for 14 days.

## The Stack That Costs $0

**n8n (self-hosted)** — The workflow engine. I run it on a $5/month DigitalOcean droplet, but you can run it locally on a Raspberry Pi or an old laptop. The community edition has no node limits, no execution caps, no user limits. Compare that to Zapier's free tier: 100 tasks/month, 5 zaps, no multi-step workflows.

**PostgreSQL** — Same droplet. Stores webhook payloads, transformation results, state between runs. One database, schemas per project.

**Caddy** — Reverse proxy with automatic HTTPS via Let's Encrypt. One config file, zero maintenance.

**GitHub Actions** — CI/CD for the n8n instance itself, plus standalone scripts. 2,000 free minutes/month on private repos.

**Uptime Kuma** — Self-hosted monitoring. Pings endpoints, checks SSL expiry, sends alerts to Telegram/email/Slack webhook. Runs in Docker alongside n8n.

Total infrastructure: ~$5/month for the VPS. If you already have a server, it's literally zero.

## A Real Workflow: Invoice → Notion → Telegram

Every Friday I used to manually copy invoice data from Stripe into Notion, then message my accountant on Telegram. Now:

1. **Stripe webhook** → n8n catches `invoice.payment_succeeded`
2. **Function node** extracts: customer email, amount, invoice URL, metadata (project ID)
3. **Notion node** creates page in "Invoices" database with those properties
4. **HTTP Request node** posts formatted message to Telegram bot webhook
5. **Error workflow** catches failures, retries 3x with exponential backoff, then alerts me via Telegram

Setup time: 45 minutes. Runs every Friday since March. Zero failures.

The Notion node uses the official API — no community wrapper. n8n's built-in nodes handle auth, pagination, rate limiting. I've never hit Notion's rate limits because n8n batches automatically.

## The "Free Tier" Trap

I wasted three weeks on Make (formerly Integromat). Their free tier: 1,000 operations/month, 2 scenarios. Sounds fine until you realize one "operation" = one module execution. A 5-step workflow run = 5 operations. My invoice flow alone burns 150 operations/month. Add a few more flows and you're upgrading.

n8n self-hosted: unlimited executions. The only cost is the server.

Same story with Pipedream — generous free tier, but workflow state disappears after 30 days unless you pay. n8n keeps execution history forever (or until you prune it).

## Where It Breaks

**Self-hosting is a tax.** You own uptime, backups, updates, SSL renewal (Caddy handles this), log rotation, disk space. Last month the droplet hit 95% disk because n8n's execution logs weren't rotating. I added a cron job:

```bash
0 3 * * * docker exec n8n n8n execute:command --command="prune --max-age=30d"
```

Now it keeps 30 days. Problem solved, but I had to know to look.

**No managed support.** When n8n 1.0 dropped breaking changes, my webhook URLs changed. I caught it because Uptime Kuma alerted me. If you can't debug a Docker container at 11 PM, this stack isn't for you.

**Node gaps.** n8n has 400+ nodes, but obscure APIs (looking at you, obscure CRM) need custom HTTP Request nodes. You're writing raw JSON, handling auth manually, parsing responses. It works — I've done it for 12 APIs — but it's slower than a pre-built node.

## The Migration Path

If you're on Zapier/Make/Pipedream now:

1. **Export** your workflow logic (not the platform config — the actual steps)
2. **Recreate one flow** in n8n locally. Test with real data.
3. **Run parallel** for two weeks. Compare outputs.
4. **Cut over** when confidence is high.

Don't migrate everything at once. I moved 3 flows, kept 2 on Zapier for a month. The mental switch cost is real.

## What I'd Do Differently

Start with **docker-compose** from day one. My first attempt was a bare-metal install — updating n8n meant downtime, config drift, "works on my machine" syndrome. The compose file:

```yaml
version: '3.8'
services:
  n8n:
    image: n8nio/n8n:latest
    restart: unless-stopped
    ports:
      - "5678:5678"
    environment:
      - N8N_HOST=automation.mydomain.com
      - N8N_PROTOCOL=https
      - WEBHOOK_URL=https://automation.mydomain.com/
      - GENERIC_TIMEZONE=America/New_York
    volumes:
      - n8n_data:/home/node/.n8n
    depends_on:
      - postgres

  postgres:
    image: postgres:15-alpine
    restart: unless-stopped
    environment:
      - POSTGRES_DB=n8n
      - POSTGRES_USER=n8n
      - POSTGRES_PASSWORD_FILE=/run/secrets/postgres_password
    volumes:
      - postgres_data:/var/lib/postgresql/data
    secrets:
      - postgres_password

  caddy:
    image: caddy:alpine
    restart: unless-stopped
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./Caddyfile:/etc/caddy/Caddyfile
      - caddy_data:/data
      - caddy_config:/config
    depends_on:
      - n8n

volumes:
  n8n_data:
  postgres_data:
  caddy_data:
  caddy_config:

secrets:
  postgres_password:
    file: ./secrets/postgres_password.txt
```

One `docker-compose up -d` and the stack is reproducible. Moving servers takes 10 minutes.

## The Honest Calculation

| Approach | Monthly Cost | Time to Maintain | Vendor Lock-in |
|----------|-------------|------------------|----------------|
| Zapier Professional | $49 | 0 hrs | High |
| Make Core | $29 | 0 hrs | High |
| n8n Cloud | $20 | 0 hrs | Medium |
| **Self-hosted n8n** | **$5** | **~2 hrs** | **None** |

Two hours a month for updates
