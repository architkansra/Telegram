# Zero-cost automation

# Zero‑Cost Automation: How I Run a Full‑Stack Workflow Without Spending a Dollar

When I first tried to automate the weekly sales‑report pipeline at my last job, the only budget I had was “zero.” I needed a solution that could pull data from a PostgreSQL database, transform it with Python, push the result to a Google Sheet, and notify the team on Slack — all without a single paid subscription. Below is the exact stack, the steps I took, and the numbers that proved it works.

## The Core Stack (All Free Tiers)

| Layer | Tool | Free‑tier limits that mattered to me |
|-------|------|--------------------------------------|
| Scheduler | **GitHub Actions** | 2,000 minutes/month on public repos (private repos get 500 min) |
| Compute | **GitHub‑hosted runners** (ubuntu‑latest) | Same minute pool as above |
| Secrets & Config | **GitHub repository secrets** | Unlimited |
| Data source | **PostgreSQL** (self‑hosted on a $0 VPS via Oracle Cloud Free Tier) | 2 vCPU, 1 GB RAM, 50 GB storage |
| Transformation | **Python 3.11** + **pandas**, **sqlalchemy** | No cost |
| Destination | **Google Sheets API** (service account) | 500 writes/minute, 60 reads/minute |
| Notification | **Incoming Slack webhook** | Unlimited messages |
| Monitoring | **GitHub Actions workflow run logs** | Built‑in |

All of these services have generous free tiers that have not changed in years, so the same pipeline runs today exactly as it did when I first built it.

## Step‑by‑Step Build

### 1. Provision the Database (One‑time)
```bash
# On the Oracle Cloud free VM
sudo apt update && sudo apt install -y postgresql postgresql-contrib
sudo -u postgres psql -c "CREATE DATABASE sales;"
sudo -u postgres psql -c "CREATE USER etl WITH ENCRYPTED PASSWORD 'changeme';"
sudo -u postgres psql -c "GRANT ALL PRIVILEGES ON DATABASE sales TO etl;"
```
*Result:* a persistent PostgreSQL instance that costs nothing as long as the VM stays within the free‑tier limits.

### 2. Create a Service Account for Google Sheets
1. Open the Google Cloud Console → **IAM & Admin → Service Accounts**.  
2. Create a new account, grant **Editor** on the target spreadsheet.  
3. Download the JSON key and store it as a GitHub secret named `GCP_SA_KEY`.

### 3. Add a Slack Incoming Webhook
1. In Slack → **Apps → Manage → Custom Integrations → Incoming Webhooks**.  
2. Pick the channel, copy the URL, save it as `SLACK_WEBHOOK_URL` in GitHub secrets.

### 4. Write the ETL Script (`etl/run.py`)
```python
import os, json, pandas as pd
from sqlalchemy import create_engine
import gspread
from oauth2client.service_account import ServiceAccountCredentials
import requests

# ---- Config from secrets ----
pg_dsn = os.getenv("PG_DSN")                     # postgresql://etl:changeme@host:5432/sales
gcp_key = json.loads(os.getenv("GCP_SA_KEY"))
slack_url = os.getenv("SLACK_WEBHOOK_URL")

# ---- Extract ----
engine = create_engine(pg_dsn)
df = pd.read_sql("SELECT * FROM weekly_sales WHERE week = date_trunc('week', now()) - interval '1 week'", engine)

# ---- Transform ----
summary = df.groupby("region")["amount"].sum().reset_index()
summary["week"] = pd.Timestamp.now().strftime("%Y-%W")

# ---- Load to Google Sheets ----
scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_dict(gcp_key, scope)
gc = gspread.authorize(creds)
sh = gc.open_by_key(os.getenv("GSHEET_ID"))
ws = sh.worksheet("weekly_summary")
ws.append_rows(summary.values.tolist(), value_input_option="RAW")

# ---- Notify Slack ----
payload = {"text": f"✅ Weekly sales summary updated – {len(summary)} regions processed."}
requests.post(slack_url, json=payload)
```
*Lines of code:* ~45.  
*Runtime on a GitHub‑hosted runner:* ~12 seconds.

### 5. Wire It Up in GitHub Actions (`.github/workflows/weekly.yml`)
```yaml
name: Weekly Sales Summary
on:
  schedule:
    - cron: "0 6 * * 1"   # every Monday 06:00 UTC
  workflow_dispatch:      # manual trigger for testing

jobs:
  etl:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    env:
      PG_DSN: ${{ secrets.PG_DSN }}
      GCP_SA_KEY: ${{ secrets.GCP_SA_KEY }}
      SLACK_WEBHOOK_URL: ${{ secrets.SLACK_WEBHOOK_URL }}
      GSHEET_ID: ${{ secrets.GSHEET_ID }}
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - name: Install deps
        run: pip install -r etl/requirements.txt
      - name: Run ETL
        run: python etl/run.py
```
*Minutes consumed per run:* ~0.3 min.  
*Monthly budget:* ~1.2 min (well under the 500 min private‑repo limit).

## Results I Measured

| Metric | Before Automation | After Automation |
|--------|-------------------|------------------|
| Manual time per week | 2 h 15 min | 0 min (hands‑off) |
| Error rate (copy‑paste) | 3‑4 per
