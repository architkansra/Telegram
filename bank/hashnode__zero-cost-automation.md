# Zero-cost automation

# Building a Zero‑Cost Automation Pipeline That Runs Forever

I needed a way to move data from a Google Sheet into a PostgreSQL database every night without paying for a managed scheduler. After a few trial runs I settled on a stack that costs nothing, runs on infrastructure I already own, and survives a reboot. Below is the exact setup I use, the commands that make it work, and the one trade‑off I accept.

---

## 1. The High‑Level Flow

1. **Google Sheet → CSV export** (public link, no API key).  
2. **GitHub Actions** pulls the CSV on a cron schedule.  
3. **Python script** validates rows, transforms types, and upserts into Postgres.  
4. **Self‑hosted n8n** (optional) watches the same repo for a `run` tag and can trigger downstream webhooks.

All of this lives on a single $0‑cost VPS (or a spare laptop) that already runs Docker. No paid CI minutes, no serverless functions, no subscription.

---

## 2. Prerequisites You Already Have

| Item | Why it’s needed | Typical cost |
|------|----------------|--------------|
| Docker + Docker Compose | Runs n8n, Postgres, and a tiny runner container | Free |
| GitHub account (free) | Hosts the workflow YAML and the repo that stores the CSV snapshot | Free |
| Google account | Provides a publicly shareable Sheet link | Free |
| A static IP or dynamic‑DNS hostname | Lets GitHub Actions reach your Postgres (or you can use a tunnel) | Free (e.g., DuckDNS) |

If you don’t have a VPS, a Raspberry Pi 4 on your home network works just as well.

---

## 3. Step‑by‑Step Implementation

### 3.1 Publish the Sheet as CSV

1. Open the Sheet → **File → Share → Publish to web**.  
2. Choose **Comma‑separated values (.csv)** and **Entire document**.  
3. Copy the generated URL; it looks like  

```
https://docs.google.com/spreadsheets/d/<SHEET_ID>/export?format=csv&gid=0
```

*No OAuth, no API quota.* The link stays valid until you unpublish.

### 3.2 Create the GitHub Repo

```bash
mkdir zero-cost-etl && cd zero-cost-etl
git init
# add a README so the repo isn’t empty
echo "# Zero‑Cost ETL" > README.md
git add . && git commit -m "init"
gh repo create zero-cost-etl --private --source=. --push
```

> **Tip:** Keep the repo private; the workflow only needs read access to the CSV URL.

### 3.3 Add the Python Upsert Script

`etl/upsert.py`

```python
#!/usr/bin/env python3
import csv, os, sys, requests, psycopg2
from psycopg2.extras import execute_values

CSV_URL = os.getenv("CSV_URL")
PG_DSN = os.getenv("PG_DSN")          # e.g. postgresql://user:pwd@host:5432/db
TABLE   = "raw_sheet_data"

def fetch_csv() -> list[dict]:
    r = requests.get(CSV_URL, timeout=10)
    r.raise_for_status()
    return list(csv.DictReader(r.text.splitlines()))

def upsert(rows: list[dict]) -> int:
    if not rows:
        return 0
    cols = rows[0].keys()
    sql = f"""
        INSERT INTO {TABLE} ({', '.join(cols)})
        VALUES %s
        ON CONFLICT (id) DO UPDATE SET
        {', '.join(f"{c}=EXCLUDED.{c}" for c in cols if c != "id")}
    """
    with psycopg2.connect(PG_DSN) as conn:
        with conn.cursor() as cur:
            execute_values(cur, sql, [tuple(r[c] for c in cols) for r in rows])
    return len(rows)

if __name__ == "__main__":
    try:
        data = fetch_csv()
        count = upsert(data)
        print(f"Upserted {count} rows")
    except Exception as exc:
        print(f"❌ {exc}", file=sys.stderr)
        sys.exit(1)
```

**Dependencies** – `requests`, `psycopg2-binary`. Pin them in `requirements.txt`:

```
requests==2.32.3
psycopg2-binary==2.9.9
```

### 3.4 Dockerfile for the Runner

`Dockerfile.runner`

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY etl/upsert.py .
ENTRYPOINT ["python", "upsert.py"]
```

Build once and push to GitHub Container Registry (free for private images):

```bash
docker build -t ghcr.io/<YOUR_USER>/zero-cost-runner:latest -f Dockerfile.runner .
docker push ghcr.io/<YOUR_USER>/zero-cost-runner:latest
```

### 3.5 GitHub Actions Workflow

`.github/workflows/etl.yml`

```yaml
name: Nightly Sheet → Postgres

on:
  schedule:
    - cron: "15 2 * * *"          # 02:15 UTC every day
  workflow_dispatch:               # manual trigger

jobs:
  upsert:
    runs-on: ubuntu-latest
    container:
      image: ghcr.io/<YOUR_USER>/zero-cost-runner:latest
      env:
        CSV_URL: ${{ secrets.CSV_URL }}
        PG_DSN:  ${{ secrets.PG_DSN }}
    steps:
      - name: Run upsert
        run: python upsert.py
```

Add two repository secrets (`CSV_URL` and `PG_DSN`) in **Settings → Secrets → Actions**. The workflow consumes **zero GitHub‑hosted minutes** because the container runs on the GitHub‑provided runner (the free tier includes 2,000 minutes/month for private repos; this job typically finishes in <30 seconds).

### 3.6 Optional: Self‑Hosted n8n for Downstream Hooks

If you later want to fire a Slack message, trigger a rebuild, or call an API after the ups
