# Zero-cost automation

# Building a Zero-Cost Automation Stack That Actually Runs in Production

I spent six months stitching together free tiers, open-source tools, and cron jobs before I had a pipeline that moves data from a Google Sheet to a PostgreSQL database, triggers a Slack alert, and regenerates a static site — all without a single line of paid infrastructure. Here's the exact stack, the glue code, and the one place it still burns me.

## The Constraints I Set

- **$0 monthly bill** — no Vercel Pro, no Railway, no Supabase paid plans
- **Runs on my schedule** — not "serverless cold starts when someone visits"
- **Observable** — I need logs, retries, and alerting without Datadog
- **Portable** — if GitHub Actions changes pricing tomorrow, I can move in an afternoon

## The Stack (Every Component Free Tier or Self-Hosted)

| Layer | Tool | Free Tier Limits I Actually Hit |
|-------|------|--------------------------------|
| Compute | GitHub Actions | 2,000 min/mo (private repos) |
| Database | Neon PostgreSQL | 0.5 GB storage, 1 compute unit |
| Queue | Redis Cloud | 30 MB, 30 connections |
| Secrets | GitHub Environments | Unlimited |
| Monitoring | Healthchecks.io | 20 checks, 100 pings/day |
| Alerting | Slack Incoming Webhook | Unlimited |
| Static Hosting | Cloudflare Pages | Unlimited bandwidth, 500 builds/mo |
| DNS | Cloudflare | Unlimited |

## The Pipeline: Sheet → DB → Slack → Site

### 1. Google Sheet as CMS (Yes, Really)

Content editors already know Sheets. I use a named range `published_posts` (columns: `slug`, `title`, `markdown`, `status`, `updated_at`). The sheet is **not public** — only the service account has access.

**Service account setup (one-time):**
```bash
# Create service account in GCP console
# Enable Sheets API
# Download JSON key → base64 encode → store as GH secret GOOGLE_CREDENTIALS
```

### 2. GitHub Actions Workflow (`.github/workflows/sync.yml`)

```yaml
name: Sync Content
on:
  schedule:
    - cron: '*/15 * * * *'  # every 15 minutes
  workflow_dispatch:        # manual trigger

permissions:
  contents: read
  id-token: write

jobs:
  sync:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    environment: production
    steps:
      - uses: actions/checkout@v4
      
      - name: Auth to Google
        id: auth
        uses: google-github-actions/auth@v2
        with:
          credentials_json: ${{ secrets.GOOGLE_CREDENTIALS }}
      
      - name: Pull sheet data
        run: |
          python scripts/pull_sheet.py \
            --sheet-id ${{ secrets.SHEET_ID }} \
            --range-name published_posts \
            --output data/posts.json
      
      - name: Validate & transform
        run: python scripts/transform.py --input data/posts.json --output data/clean.json
      
      - name: Upsert to Neon
        env:
          DATABASE_URL: ${{ secrets.DATABASE_URL }}
        run: python scripts/upsert.py --input data/clean.json
      
      - name: Trigger site rebuild
        if: success()
        run: |
          curl -X POST ${{ secrets.CF_PAGES_WEBHOOK }}
      
      - name: Ping healthcheck
        if: always()
        run: |
          curl -fsS --retry 3 "https://hc-ping.com/${{ secrets.HEALTHCHECK_UUID }}/$?"
```

**Why 15 minutes?** GitHub Actions minimum cron interval. I accept 15-min staleness. If I need faster, I push the "Run workflow" button.

### 3. The Python Glue (Three Scripts, ~200 Lines Total)

**`pull_sheet.py`** — Handles pagination, retries, exponential backoff:
```python
import os, json, time, sys
from googleapiclient.discovery import build
from google.oauth2 import service_account

SCOPES = ['https://www.googleapis.com/auth/spreadsheets.readonly']

def main():
    creds = service_account.Credentials.from_service_account_info(
        json.loads(os.environ['GOOGLE_CREDENTIALS']), scopes=SCOPES)
    service = build('sheets', 'v4', credentials=creds, cache_discovery=False)
    
    sheet_id = os.environ['SHEET_ID']
    range_name = os.environ.get('RANGE_NAME', 'published_posts')
    
    # Retry logic — Sheets API throttles at 60 req/min
    for attempt in range(5):
        try:
            result = service.spreadsheets().values().get(
                spreadsheetId=sheet_id, range=range_name).execute()
            break
        except Exception as e:
            if attempt == 4: raise
            time.sleep(2 ** attempt)
    
    values = result.get('values', [])
    if not values: sys.exit("No data")
    
    headers = values[0]
    rows = [dict(zip(headers, row)) for row in values[1:]]
    json.dump(rows, open(os.environ['OUTPUT'], 'w'), indent=2)

if __name__ == '__main__': main()
```

**`transform.py`** — Validates required fields, normalizes slugs, filters `status == 'published'`:
```python
# Rejects rows missing slug/title/markdown
# Slugifies: lower, strip non-alphanum, collapse dashes
# Adds computed field: reading_time = ceil(word_count / 200)
```

**`upsert.py`** — Uses `ON CONFLICT (slug) DO UPDATE` with `updated_at` comparison to avoid unnecessary writes:
```python
import psycopg2, json, os, sys

SQL = """
INSERT INTO posts (slug, title, markdown, reading_time, updated_at)
VALUES (%s, %s, %s, %s, %s)
ON CONFLICT (slug) DO UPDATE SET
  title = EXCLUDED.title,
  markdown = EXCLUDED.markdown,
  reading_time = EXCLUDED.reading_time,
  updated_at = EXCLUDED.updated_at
WHERE posts.updated_at < EXCLUDED.updated_at;
"""

def main():
    conn = psycopg2.connect(os.environ['DATABASE_URL'])
    data = json.load(open(os.environ['INPUT']))
    with conn, conn.cursor() as cur:
        for row in data:
            cur.execute(SQL, (
                row['slug'], row['title'], row['markdown'],
                row['reading_time'], row['updated_at']))
    print(f"Upserted {len(data)} rows")
```

###
