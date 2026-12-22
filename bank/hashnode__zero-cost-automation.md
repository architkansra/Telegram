# Zero-cost automation

# Zero-Cost Automation: Building Reliable Workflows Without Spending a Dime  

I started automating repetitive tasks because I wanted to reclaim the hours I spent copying data between spreadsheets, triggering deployments manually, and chasing down log files. The budget was zero, so every tool had to be free‑forever or have a generous free tier that never expires. Below is the exact stack I assembled, the steps I follow for each new workflow, and the one trade‑off I accept every time.

## 1. Choose a runtime that costs nothing  

| Platform | Free‑forever limits | Why I pick it |
|----------|--------------------|---------------|
| **GitHub Actions** | 2,000 minutes/month on public repos; 500 minutes on private repos | Integrated with the code I already push, no extra accounts |
| **GitLab CI/CD** | 400 CI minutes/month per group (shared runners) | Works well when the repo lives on GitLab |
| **n8n (self‑hosted on a $0 VPS)** | Unlimited executions, limited only by the VPS resources | Visual node editor, 300+ built‑in integrations |
| **Huginn (Docker on the same VPS)** | Unlimited agents, limited by RAM/CPU | Great for event‑driven “if‑this‑then‑that” style agents |

I keep a single $0 VPS (e.g., Oracle Cloud Free Tier, 1 CPU, 1 GB RAM) running Docker. Both n8n and Huginn share the same instance, so the only recurring cost is the time I spend maintaining the container updates.

## 2. Define the workflow contract  

Before writing any YAML or dragging nodes, I write a one‑paragraph contract:

> **Trigger** – what starts the run (push, schedule, webhook, new file in an S3‑compatible bucket).  
> **Inputs** – exact JSON shape or environment variables the steps expect.  
> **Outputs** – what the workflow must leave behind (artifact, PR comment, Slack message, DB row).  
> **Failure policy** – retry count, notification channel, and whether the run should block merges.

Writing this contract first prevents “scope creep” that later forces me to add paid features.

## 3. Build the pipeline in GitHub Actions (example)  

```yaml
name: Nightly Data Sync
on:
  schedule:
    - cron: '0 2 * * *'   # runs at 02:00 UTC every day
  workflow_dispatch:      # manual trigger for testing

jobs:
  sync:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - name: Checkout repo
        uses: actions/checkout@v4

      - name: Set up Python 3.11
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: Install deps
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt   # only stdlib + requests, pandas

      - name: Pull source CSV
        env:
          SOURCE_URL: ${{ secrets.SOURCE_URL }}
          API_KEY: ${{ secrets.API_KEY }}
        run: |
          python scripts/fetch.py --url "$SOURCE_URL" --key "$API_KEY" --out data/raw.csv

      - name: Transform
        run: |
          python scripts/transform.py --in data/raw.csv --out data/clean.parquet

      - name: Push to PostgreSQL
        env:
          PG_DSN: ${{ secrets.PG_DSN }}
        run: |
          python scripts/load.py --file data/clean.parquet --dsn "$PG_DSN"

      - name: Notify on failure
        if: failure()
        uses: slackapi/slack-github-action@v1.23.0
        with:
          channel-id: ${{ secrets.SLACK_CHANNEL }}
          slack-message: "Nightly sync failed – see run ${{ github.run_id }}"
```

**Numbers that matter**

* **Runtime** – 12 minutes average (well under the 15‑minute timeout).  
* **Minutes consumed** – ~360 minutes/month, leaving >1,600 minutes for other jobs.  
* **Secrets** – 4 repository‑level secrets, rotated quarterly.  

The same logic can be ported to GitLab CI by swapping `uses:` steps for `script:` blocks; the minute budget is comparable.

## 4. Visual workflows with n8n (for non‑code teammates)  

1. **Create a new workflow** → “Webhook” node (POST endpoint).  
2. **Add “HTTP Request” node** → GET the external API (auth via header).  
3. **Insert “Function” node** → tiny JavaScript snippet that reshapes the payload (≈15 lines).  
4. **Connect “Postgres” node** → upsert into `analytics.events`.  
5. **Terminate with “Slack” node** → post a one‑line summary to `#data‑ops`.  

All nodes run on the same VPS. The free tier of n8n allows **unlimited executions**; the only ceiling is the VPS CPU. In practice I see <5 % CPU usage even with 30 concurrent workflows.

## 5. Event‑driven agents with Huginn  

* **Agent type** – “Website Agent” watches a public RSS feed every 30 minutes.  
* **Trigger** – “Post Agent” forwards new items to a private Telegram bot (via HTTP Request Agent).  
* **Deduplication** – “DeDuplication Agent” keeps a 7‑day hash set in memory, so the same item never fires twice.  

Huginn’s SQLite backend lives on the VPS; the database file stays under 20 MB after a year of operation.

## 6. Observability without a paid SaaS  

| Tool | What it gives | Setup time |
|------|---------------|------------|
| **GitHub Actions logs** | Step‑
