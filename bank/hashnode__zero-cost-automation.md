# Zero-cost automation

# Zero-Cost Automation: How I Run 47 Daily Tasks Without Paying for Tools

I used to spend $340 a month on automation subscriptions. Zapier's Team plan, Make's Pro tier, a handful of single-purpose SaaS tools that each solved one narrow problem. Then a client project forced me to rebuild everything on a $0 budget. Three years later, I haven't gone back.

Here's the stack that replaced all of it, the specific workflows I run, and the one trade-off nobody mentions in the tutorials.

## The Core Stack

**n8n self-hosted on a $5 DigitalOcean droplet** — This is the only money I spend, and it's optional. You can run n8n locally or on any VPS. The Community Edition gives you 400+ nodes, custom functions, webhooks, and no execution limits. I process roughly 12,000 workflow runs per month on a 1GB RAM droplet at 15% CPU utilization.

**PostgreSQL on the same droplet** — n8n's default SQLite works fine under light load. Switch to Postgres once you hit ~50 concurrent executions or need reliable queue persistence. The migration takes 20 minutes using n8n's built-in CLI command.

**Cloudflare Tunnel** — Exposes my local n8n instance to the internet without opening ports, managing SSL certs, or configuring nginx. Free for personal use. Adds ~50ms latency per request, negligible for async workflows.

**GitHub Actions** — Handles scheduled jobs, repository dispatch events, and any workflow that needs to run in a clean environment. 2,000 free minutes/month on private repos. I use it for weekly report generation, dependency audits, and backup verification.

**Google Apps Script** — The glue layer for anything Google Workspace. Reads/writes Sheets, sends Gmail, manages Drive files, creates Calendar events. Zero cost, runs on Google's infrastructure, 30-second execution limit (6 minutes for Workspace accounts).

**Python scripts on cron** — For data transformation, API pagination, file processing, and anything that needs real libraries (pandas, requests, beautifulsoup4). Runs on the same droplet via systemd timers.

## Workflow 1: Lead Capture → Enrichment → CRM → Slack

**Trigger:** Typeform webhook → n8n

**Steps:**
1. Validate payload schema (reject malformed submissions instantly)
2. Clearbit enrichment via HTTP Request node — company size, tech stack, funding history
3. Dedupe against Airtable base (primary key: email domain + role)
4. Create Pipedrive deal with custom fields mapped from enrichment data
5. Post formatted card to #leads Slack channel with "Claim" button (interactive component → n8n webhook → assigns deal owner)
6. Log everything to PostgreSQL audit table with correlation ID

**Execution time:** 2.3 seconds median, 8 seconds p95
**Monthly volume:** ~850 runs
**Cost:** $0 marginal

The Clearbit call is the only external API with rate limits (600/minute on free tier). I batch enrichments via a nightly cron job for bulk imports.

## Workflow 2: Invoice Generation → Delivery → Reconciliation

**Trigger:** Stripe `invoice.paid` webhook → n8n

**Steps:**
1. Fetch line items, customer metadata, tax rates
2. Render HTML template with Jinja2 (custom Function node) → convert to PDF via `wkhtmltopdf` binary on droplet
3. Upload to Google Drive (Apps Script web app endpoint) → returns file ID
4. Email PDF via SendGrid free tier (100/day) with dynamic template
5. Create Xero invoice via API (idempotency key = Stripe invoice ID)
6. Daily reconciliation job (GitHub Actions, 2 AM UTC): pull Stripe payouts, match against Xero bank transactions, flag discrepancies to Google Sheet

**Tools involved:** n8n, Python (pdf generation), Apps Script, GitHub Actions, SendGrid free tier
**Monthly volume:** ~320 invoices
**Failure rate:** 0.3% (almost always Stripe metadata missing tax_number for EU customers)

## Workflow 3: Content Pipeline — Idea → Draft → Publish → Distribute

**Trigger:** Manual n8n form (I fill it on my phone) OR scheduled cron for recurring series

**Steps:**
1. Create Notion page in "Content Pipeline" database with status = "Drafting"
2. Trigger n8n workflow that:
   - Fetches top 10 Google results for target keyword (SerpAPI free tier: 100 searches/month)
   - Extracts headings, word counts, common subtopics via Python + BeautifulSoup
   - Generates detailed outline using local Ollama instance (llama3.1:8b) — prompt template stored in n8n credentials
   - Writes outline back to Notion page
3. When I move status to "Review," GitHub Action picks it up:
   - Pulls Notion content via API
   - Converts to Markdown with front matter
   - Commits to `content/posts/` branch
   - Opens PR with preview link (Netlify deploy preview)
4. On merge: static site builds, deploys to Cloudflare Pages
5. Distribution workflow (n8n, runs 1 hour post-publish):
   - Creates LinkedIn post via API (personal token)
   - Schedules 3 tweets via Buffer free tier (10 posts/month)
   - Adds to newsletter queue (Buttondown API, free tier: 1,000 subscribers)
   - Pings IndexNow API for instant Bing/Yandex indexing

**Time from "I have an idea" to "published and distributed":** 12 minutes of my active time, 45 minutes wall-clock
**Monthly volume:** 8-12 articles
**Cost:** $0 (Ollama runs locally on same droplet, 4GB RAM allocated)

## Workflow 4: Infrastructure Monitoring → Alerting → Auto-Remediation

**Trigger:** Prometheus alerts → Alertmanager → n8n webhook

**Steps:**
1. Parse alert labels/annotations
2. Check runbook repository (GitHub) for matching remediation playbook
3. If playbook exists and confidence > 0.8: execute via SSH (restart service, clear disk, scale replica)
4. Post result to #ops Slack with "Undo" button (reverts action via inverse playbook)
5. If no playbook or low confidence: page on-call via Opsgenie free tier (5 users)
6. Log all actions to PostgreSQL with before/after state snapshots

**Playbooks I've written:** 23
**Auto-remediation success rate:** 67% (mostly
