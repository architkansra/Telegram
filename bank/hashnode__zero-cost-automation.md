# Zero-cost automation

# How I Built a Complete Automation Stack Without Spending a Dollar

I used to think automation required Zapier subscriptions, Make.com plans, or custom infrastructure. Then I hit a project where the budget was literally zero. Not "low budget"—zero. That constraint forced me to discover tools and patterns that have since replaced paid solutions in my daily workflow.

Here's the exact stack I built, what it costs to run, and where it breaks.

## The Core Philosophy

**Automation is just moving data between APIs on a schedule.** Everything else is UI, monitoring, and convenience. If you're willing to write a little code and maintain your own runners, the "platform" layer becomes optional.

My criteria for every component:
- Runs on free tiers indefinitely (not trials)
- No credit card required to start
- Self-hostable if the free tier disappears
- Standard protocols (HTTP, cron, SQL) so migration is trivial

## The Stack

### 1. Execution: GitHub Actions

**Why not cron on a VPS?** Because I don't want to manage a server. GitHub Actions gives me 2,000 free minutes/month on private repos (unlimited on public), matrix builds, secrets management, and a YAML syntax I already know.

**What I run there:**
- Daily data pulls from 12 APIs
- Weekly report generation and email delivery
- On-demand workflows triggered by `workflow_dispatch` or repository dispatch events

**A real workflow file** (`.github/workflows/daily-sync.yml`):

```yaml
name: Daily Data Sync
on:
  schedule:
    - cron: '15 6 * * *'  # 6:15 AM UTC
  workflow_dispatch:

jobs:
  sync:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt
      - env:
          NOTION_TOKEN: ${{ secrets.NOTION_TOKEN }}
          AIRTABLE_KEY: ${{ secrets.AIRTABLE_KEY }}
          SENDGRID_KEY: ${{ secrets.SENDGRID_KEY }}
        run: python sync.py
```

**The catch:** 2,000 minutes sounds like a lot. My 12-API sync takes ~3 minutes. That's 90 minutes/month. But if a workflow hangs (network timeout, rate limit), it burns minutes until the 15-minute timeout. I've lost ~400 minutes in a month to two stuck runs. Now every job has a hard timeout and I monitor the Actions dashboard weekly.

### 2. Database: Supabase (PostgreSQL)

**Free tier:** 500 MB database, 1 GB file storage, 2 GB bandwidth/month, 50 MB row size limit.

I store:
- Raw API responses (JSONB columns) for replay/debugging
- Normalized tables for reporting
- A `runs` table logging every execution: status, duration, rows affected, error message

**Schema example:**

```sql
create table runs (
  id bigserial primary key,
  workflow text not null,
  started_at timestamptz default now(),
  finished_at timestamptz,
  status text check (status in ('running','success','failed')),
  rows_affected int,
  error text
);

create table notion_pages (
  id text primary key,
  title text,
  properties jsonb,
  last_synced timestamptz,
  raw_response jsonb
);
```

**Why not SQLite on the runner?** Because I need persistence across runs and I want to query from elsewhere (Metabase, direct SQL). Supabase also gives me a REST API and realtime subscriptions if I ever need them.

**The catch:** 500 MB fills fast if you log full API responses. I added a pg_cron job (runs via Supabase's built-in pg_cron extension) that deletes `raw_response` older than 30 days and truncates `runs` to 10,000 rows.

### 3. Scheduling & Orchestration: GitHub Actions + Repository Dispatch

For complex dependencies (job B only after job A succeeds), I don't use a workflow engine. I use **repository dispatch events** between repos.

**Repo A** (data collection) finishes successfully → triggers **Repo B** (report generation):

```yaml
# End of Repo A's workflow
- name: Trigger downstream
  if: success()
  uses: peter-evans/repository-dispatch@v3
  with:
    token: ${{ secrets.PAT }}
    repository: myorg/report-generator
    event-type: data-ready
    client-payload: '{"run_id": "${{ github.run_id }}", "date": "${{ github.event.schedule }}" }'
```

**Repo B** listens:

```yaml
on:
  repository_dispatch:
    types: [data-ready]
```

This gives me visible dependency chains in the Actions UI without a separate orchestrator.

**The catch:** No built-in retry logic for the dispatch itself. If Repo B is down or the PAT expires, the chain breaks silently. I added a "dead letter" check: a daily workflow in Repo A that queries Supabase for runs marked `success` in the last 24h but missing a corresponding Repo B run.

### 4. Notifications: SendGrid (100 emails/day free) + ntfy.sh

**SendGrid** for reports to stakeholders. **ntfy.sh** for instant push alerts to my phone when something fails.

```python
# In my Python error handler
import requests

def alert_failure(run_id, error):
    # Push to phone via ntfy
    requests.post(
        "https://ntfy.sh/my-unique-topic-name",
        data=f"❌ Sync failed (run {run_id}): {error}".encode(),
        headers={"Priority": "urgent", "Tags": "warning"}
    )
    # Email via SendGrid
    sg = sendgrid.SendGridAPIClient(os.environ['SENDGRID_KEY'])
    sg.send(sendgrid.Mail(
        from_email='alerts@mydomain.com',
        to_emails='me@mydomain.com',
        subject=f'Automation failure: run {run_id}',
        plain_text_content=error
    ))
```

**ntfy.sh** is free, no account needed, works on any device. I subscribe to the topic in the ntfy app (F-Droid/Play Store) and get push notifications instantly.

**The catch:** ntfy.sh public instance has no delivery guarantees. For critical alerts, I also write to a `alerts` table in Supabase and have a separate daily summary email.

### 5. Secrets: GitHub Environments + Supabase Vault

**GitHub Environments** let me gate secrets by branch/tag. Production workflows run on `main` and require approval (I'm the only approver, but it adds a deliberate step).

**Supabase Vault** (built into Postgres) stores API keys that my SQL functions need—like the Notion token for
