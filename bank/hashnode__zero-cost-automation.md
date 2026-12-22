# Zero-cost automation

# How I Built a Complete Automation Stack Without Spending a Dollar

I used to think automation required Zapier's $29/month plan or Make's $9/month core tier. Then I hit a project where the client had exactly $0 budget for tooling. That constraint forced me to learn what's actually possible with free tiers, open-source alternatives, and a little duct tape.

Here's the stack I now use for production workloads that processes ~40,000 tasks monthly across three different clients.

## The Core: n8n Self-Hosted

n8n's cloud version starts at €20/month. The self-hosted version is free forever if you run it yourself.

I run it on a $5/month DigitalOcean droplet (1 vCPU, 1GB RAM, 25GB SSD). That's not zero-cost, but the droplet runs PostgreSQL, Redis, and n8n simultaneously — so the automation portion is effectively free.

**Docker Compose setup I actually use:**

```yaml
version: '3.8'
services:
  postgres:
    image: postgres:15-alpine
    environment:
      POSTGRES_DB: n8n
      POSTGRES_USER: n8n
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    restart: unless-stopped

  redis:
    image: redis:7-alpine
    volumes:
      - redis_data:/data
    restart: unless-stopped

  n8n:
    image: n8nio/n8n:latest
    ports:
      - "5678:5678"
    environment:
      DB_TYPE: postgresdb
      DB_POSTGRESDB_HOST: postgres
      DB_POSTGRESDB_PORT: 5432
      DB_POSTGRESDB_DATABASE: n8n
      DB_POSTGRESDB_USER: n8n
      DB_POSTGRESDB_PASSWORD: ${DB_PASSWORD}
      N8N_BASIC_AUTH_ACTIVE: "true"
      N8N_BASIC_AUTH_USER: ${AUTH_USER}
      N8N_BASIC_AUTH_PASSWORD: ${AUTH_PASSWORD}
      WEBHOOK_URL: https://auto.mydomain.com
      GENERIC_TIMEZONE: America/New_York
    volumes:
      - n8n_data:/home/node/.n8n
    depends_on:
      - postgres
      - redis
    restart: unless-stopped

volumes:
  postgres_data:
  redis_data:
  n8n_data:
```

**What this handles for me:**
- 12 scheduled workflows (cron-style, every 15 minutes to daily)
- 8 webhook endpoints receiving from Stripe, GitHub, and custom forms
- ~3,200 executions weekly with zero failures attributable to infrastructure

**The trade-off:** You own the uptime. When the droplet OOM-kills n8n because a workflow loops infinitely (happened twice), you're the one debugging at 2 AM. No support ticket to file.

## Form Processing: Formspree + n8n Webhooks

Formspree's free tier gives you 50 submissions/month per form. I needed more.

**My workaround:** One Formspree form per client project (stays under 50/month each), each pointing to a unique n8n webhook URL. The webhook does the actual work — enrichment, Notion page creation, Slack notification, Airtable sync.

Formspree becomes just a spam-filtered, CORS-friendly HTTP endpoint. n8n does the heavy lifting.

**Concrete example:** A lead capture form for a consulting client.

1. Visitor submits → Formspree validates honeypot + rate limits
2. Formspree POSTs to `https://auto.mydomain.com/webhook/lead-capture`
3. n8n workflow:
   - Validates email format (regex node)
   - Checks Clearbit enrichment (free tier: 100/month) for company size/role
   - Creates Notion page in "Leads" database with enriched data
   - Posts to #leads Slack channel with formatted message
   - If company > 50 employees, creates Pipedrive deal via API
   - Returns 200 to Formspree (prevents retry storms)

**Cost:** $0. Clearbit free tier covers the volume. Notion API is free. Pipedrive API included in their $14/month plan the client already pays for.

## Scheduled Data Syncs: GitHub Actions as Cron

GitHub Actions gives you 2,000 free minutes/month on private repos. That's ~33 hours. Plenty for daily sync jobs.

**Real workflow:** Sync Airtable → PostgreSQL for a reporting dashboard.

```yaml
# .github/workflows/airtable-sync.yml
name: Airtable to Postgres Sync
on:
  schedule:
    - cron: '0 6 * * *'  # 6 AM UTC daily
  workflow_dispatch:

jobs:
  sync:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
          
      - name: Install deps
        run: pip install airtable-python-wrapper psycopg2-binary python-dotenv
        
      - name: Run sync
        env:
          AIRTABLE_API_KEY: ${{ secrets.AIRTABLE_API_KEY }}
          AIRTABLE_BASE_ID: ${{ secrets.AIRTABLE_BASE_ID }}
          PG_DSN: ${{ secrets.PG_DSN }}
        run: python scripts/sync_airtable.py
```

The Python script is 80 lines. Uses `upsert` (INSERT ... ON CONFLICT) so it's idempotent. Runs in ~45 seconds. Costs ~1.5 Action minutes daily = 45 minutes/month. Well under the free tier.

**Why not n8n for this?** n8n's Airtable node paginates slowly on large bases (2,000+ records). A custom script with batch inserts is 10x faster and I can version-control the logic.

## File Processing: Cloudflare Workers + R2

Cloudflare Workers free tier: 100,000 requests/day. R2 storage: 10 GB free, no egress fees.

I use this for a client who receives CSV uploads from partners via a simple HTML form.

**Architecture:**
1. Partner uploads CSV → Cloudflare Worker (multipart/form-data parser)
2. Worker validates headers, row count < 5,000, file size < 2 MB
3. Worker writes to R2 bucket with key `uploads/{timestamp}-{random}.csv`
4. Worker returns presigned URL for n8n to pick up
5. n8n workflow triggered by R2 event notification (via Worker queue) processes the CSV

**Worker code (simplified
