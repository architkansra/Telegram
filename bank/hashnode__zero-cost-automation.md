# Zero-cost automation

# Zero-Cost Automation: Building Production Workflows Without Spending a Dollar

I've spent the last three years automating everything from invoice processing to social media scheduling without paying for a single SaaS subscription. My monthly tool bill sits at $0. Here's how I do it, where it breaks, and what I'd tell my past self.

## The Stack That Costs Nothing

**Core runtime:** GitHub Actions (2,000 free minutes/month on private repos, unlimited on public). I run 47 workflows across 12 repositories. My heaviest—a daily ETL pulling 3,400 rows from Airtable, transforming with Python, pushing to PostgreSQL—takes 3 minutes. That's 90 minutes/month. Plenty of headroom.

**Scheduling:** Cron syntax in workflow YAML. No external cron service needed.

**Secrets management:** GitHub Environments with environment-specific secrets. Production gets its own approval gate. Staging auto-deploys.

**Notifications:** Discord webhooks for success/failure alerts. Slack webhooks work identically. Zero cost, instant delivery.

**Data storage:** 
- PostgreSQL on Supabase free tier (500MB, 2 projects)
- Redis on Upstash free tier (10k requests/day, 256MB)
- S3-compatible on Cloudflare R2 (10GB free, no egress fees)

**APIs:** Every service I integrate with has a generous free tier. Notion (1,000 requests/3 minutes), Airtable (5 requests/second), Google Sheets (500 requests/100 seconds). I've never hit a limit because I batch and cache.

## A Real Workflow: Invoice → Notion → Email

Every Monday at 6 AM UTC, this runs:

```yaml
name: Weekly Invoice Sync
on:
  schedule:
    - cron: '0 6 * * 1'
jobs:
  sync:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt
      - run: python sync_invoices.py
        env:
          NOTION_TOKEN: ${{ secrets.NOTION_TOKEN }}
          GMAIL_CLIENT_ID: ${{ secrets.GMAIL_CLIENT_ID }}
          GMAIL_CLIENT_SECRET: ${{ secrets.GMAIL_CLIENT_SECRET }}
          GMAIL_REFRESH_TOKEN: ${{ secrets.GMAIL_REFRESH_TOKEN }}
```

The Python script:
1. Queries Gmail for PDF attachments from `invoices@` sender (last 7 days)
2. Extracts vendor, amount, date via `pdfplumber` + regex (94% accuracy, I review the other 6%)
3. Checks Notion database for existing entry (dedupe on vendor + amount + date)
4. Creates new pages for net-new invoices
5. Posts summary to `#finance` Discord channel

Total runtime: 42 seconds. Cost: $0.

## The Pattern I Use Everywhere

**1. One script, one job.** Each workflow does one thing. Easier to debug, easier to retry, easier to read six months later.

**2. Idempotency keys everywhere.** Every external write uses a deterministic key: `sha256(vendor + amount + date)`. Re-runs don't create duplicates.

**3. Structured logging to stdout.** GitHub Actions captures it all. I grep for `ERROR` or `WARN` in the UI. No logging service needed.

**4. Local-first development.** I run every script locally with a `.env` file before pushing. `act` (the local GitHub Actions runner) catches YAML syntax errors, but I mostly just run `python script.py` directly.

**5. Secrets in 1Password, synced via CLI.** `op inject -i template.env -o .env` pulls 40+ secrets into local dev. Same secrets go to GitHub via `gh secret set` in a bootstrap script. Rotate once a quarter, takes 12 minutes.

## Where It Gets Painful

**Debugging flaky third-party APIs.** Notion returns 500s roughly 0.3% of requests. Airtable rate-limits silently if you burst. Google OAuth tokens expire every 7 days unless you request offline access and store the refresh token properly. I have a `retry_with_backoff` decorator I copy into every project:

```python
import time
import random
from functools import wraps

def retry_with_backoff(max_retries=3, base_delay=2):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_retries - 1:
                        raise
                    delay = base_delay * (2 ** attempt) + random.uniform(0, 1)
                    time.sleep(delay)
            return wrapper
    return decorator
```

**No observability stack.** When something fails at 3 AM, I get a Discord message with a stack trace. That's it. No distributed tracing, no metrics dashboard, no alerting on latency percentiles. If the workflow succeeds but takes 4x longer, I won't know until I check manually.

**The honest trade-off:** You trade operational visibility for zero cost. I accept this because these are internal tools, not customer-facing systems. If you're building something where downtime costs money, pay for Datadog or Honeycomb. The $0 stack has blind spots.

## What I'd Build Next Time

A tiny wrapper around GitHub Actions API to give me:
- Workflow run history searchable by tag
- Automatic re-run of failed jobs with exponential backoff
- Slack/Discord button to trigger manual runs with parameters

Currently a 200-line FastAPI app on my backlog. Maybe next quarter.

## Start Small

Pick one repetitive task. Write a script that does it. Put it in a repo. Add a workflow file. Push. Watch it run. Fix the three things that break. Repeat.

The compounding value isn't in any single automation—it's in the library of reliable, zero-cost building blocks you accumulate. My 47 workflows share a common `utils/` directory. New automations take hours, not days.

The bill stays at $0. The time saved compounds.
