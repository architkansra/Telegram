# Zero-cost automation

# Zero-Cost Automation: Building Production Workflows Without Paying for Tools

I've spent the last three years automating everything from invoice processing to content distribution without spending a dollar on automation platforms. No Zapier subscriptions. No Make.com bills. No n8n cloud hosting fees. Here's how I do it, the actual tools I use, and where it breaks.

## The Stack That Costs Nothing

**GitHub Actions** — 2,000 free minutes/month on private repos, unlimited on public. I run 47 workflows across 12 repositories. My heaviest workflow (daily data sync across three APIs) uses 12 minutes per run. That's 360 minutes/month. Plenty of headroom.

**Cloudflare Workers** — 100,000 free requests/day. I host webhook endpoints, scheduled triggers, and lightweight API proxies here. Cold starts average 15ms. The KV store gives me 1GB free for state persistence between runs.

**Supabase (free tier)** — 500MB database, 1GB file storage, 2GB bandwidth. I use it for logging, queue management, and storing intermediate results. PostgreSQL with row-level security means I can safely expose certain tables to client-side code when needed.

**Cron-job.org** — Unlimited free cron jobs with 1-minute granularity. I use it to trigger GitHub Actions via `repository_dispatch` when I need schedules that Actions' cron syntax can't express (like "every 10 minutes but not between 2-4 AM").

**Telegram Bot API** — Free, no rate limits that matter for notification volumes. My primary alerting channel. I have a private channel where every automation posts its heartbeat, errors, and summaries.

## A Real Workflow: Invoice → Notion → Accounting

Every morning at 6 AM, this runs:

1. **Cron-job.org** triggers a GitHub Action via `repository_dispatch`
2. **Action step 1**: Python script hits Gmail API (service account, domain-wide delegation) searching for `from:billing@vendor.com has:attachment filename:pdf`
3. **Action step 2**: Downloads PDFs to `/tmp`, runs `pdfplumber` to extract line items. Handles three different vendor formats with regex fallbacks.
4. **Action step 3**: Validates extracted data against a JSON schema. Failed parses get posted to Telegram with the raw text for manual review.
5. **Action step 4**: Upserts to Supabase `invoices` table with `vendor`, `date`, `line_items`, `total`, `pdf_url` (uploaded to Supabase Storage)
6. **Action step 5**: Calls Notion API to create/update pages in my "Invoices" database. Uses the Notion Python client with exponential backoff.
6. **Action step 6**: Posts summary to Telegram: "Processed 3 invoices, $2,847.50 total, 1 flagged for review"

Total runtime: 2 minutes 34 seconds. Cost: $0.

## The Tools I Actually Use in Code

```python
# requirements.txt for the invoice workflow
pdfplumber==0.11.4
google-auth==2.29.0
google-api-python-client==2.117.0
notion-client==2.2.1
supabase==2.3.4
pydantic==2.6.4
python-telegram-bot==21.1
```

```yaml
# .github/workflows/invoice-processing.yml
name: Process Invoices
on:
  repository_dispatch:
    types: [daily-invoice-run]
  workflow_dispatch:

jobs:
  process:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
          cache: 'pip'
      - run: pip install -r requirements.txt
      - run: python src/process_invoices.py
        env:
          GMAIL_SERVICE_ACCOUNT: ${{ secrets.GMAIL_SERVICE_ACCOUNT }}
          NOTION_TOKEN: ${{ secrets.NOTION_TOKEN }}
          SUPABASE_URL: ${{ secrets.SUPABASE_URL }}
          SUPABASE_KEY: ${{ secrets.SUPABASE_KEY }}
          TELEGRAM_BOT_TOKEN: ${{ secrets.TELEGRAM_BOT_TOKEN }}
          TELEGRAM_CHAT_ID: ${{ secrets.TELEGRAM_CHAT_ID }}
```

## Handling Secrets Without a Vault

GitHub Actions secrets are encrypted at rest and only decrypted in-memory during workflow runs. I store 23 secrets across my repos. For rotation, I have a quarterly reminder (Calendar, not automated) to regenerate API keys and update secrets. 

**Trade-off**: No automatic secret rotation. If a token leaks, I discover it when the workflow fails or I notice unusual API usage. I mitigate this by using least-privilege service accounts everywhere — the Gmail service account only has `gmail.readonly` scope, the Notion integration only accesses one database.

## Queuing and Retries Without a Queue Service

GitHub Actions doesn't have built-in queuing. I built a simple one in Supabase:

```sql
create table automation_queue (
  id bigserial primary key,
  payload jsonb not null,
  status text default 'pending', -- pending, processing, done, failed
  attempts int default 0,
  max_attempts int default 3,
  created_at timestamptz default now(),
  updated_at timestamptz default now()
);

create index on automation_queue (status, created_at) 
where status in ('pending', 'processing');
```

Workers claim jobs with:

```sql
update automation_queue
set status = 'processing', 
    attempts = attempts + 1,
    updated_at = now()
where id = (
  select id from automation_queue
  where status = 'pending' 
  and attempts < max_attempts
  order by created_at
  limit 1
  for update skip locked
)
returning *;
```

`FOR UPDATE SKIP LOCKED` gives me atomic claim without deadlocks. Runs in 3ms on the free tier.

## Monitoring That Actually Works

Every workflow ends with a heartbeat to Telegram. But I also have a "dead man's switch" — a Cloudflare Worker that runs every hour via Cron Trigger:

```javascript
// dead-mans-switch worker
export default {
  async scheduled(event, env, ctx) {
    const workflows = [
      { name: 'invoice-processing', maxAgeHours: 26 },
      { name: 'content-distribution', maxAgeHours: 26 },
      { name: 'backup-sync', maxAgeHours: 50 }
    ];
    
    for (const wf of workflows) {
