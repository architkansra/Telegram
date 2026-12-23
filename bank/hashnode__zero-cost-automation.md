# Zero-cost automation

# Zero‑Cost Automation: How I Run Recurring Tasks Without Spending a Dime

I’ve been automating repetitive work for years, and the biggest lesson I’ve learned is that you don’t need a paid SaaS subscription to get real value. Below is the exact stack I use, the steps to get it running, and the one trade‑off I accept every time.

---

## 1. Choose a runtime that lives on hardware you already own

| Option | Why it fits “zero‑cost” | Typical resource use |
|--------|------------------------|----------------------|
| **Cron + Bash/Python on a spare laptop** | Runs locally, no network dependency | < 5 % CPU, < 50 MB RAM |
| **GitHub Actions (free tier)** | 2 000 minutes/month on Ubuntu runners | 1 minute per job average |
| **Self‑hosted n8n on a Raspberry Pi 4** | Full workflow engine, no per‑execution fee | 0.5 W idle, 2 W under load |
| **IFTTT / Zapier free plans** | Good for simple “if‑this‑then‑that” links | 100 tasks/month (IFTTT), 100 tasks/month (Zapier) |

I keep a 2015 MacBook Air in a closet running **cron** for the heaviest jobs (daily database dumps, log rotation). For anything that needs a webhook or a quick HTTP call, I push a tiny workflow to **GitHub Actions**—the YAML lives in the same repo as the code it automates.

---

## 2. Write the smallest possible script that does one thing well

```bash
#!/usr/bin/env bash
# backup-db.sh – runs at 02:30 via cron
set -euo pipefail

DB_NAME="prod"
OUT_DIR="/mnt/backups/db"
DATE=$(date +%F_%H-%M)
FILE="${OUT_DIR}/${DB_NAME}_${DATE}.sql.gz"

mkdir -p "$OUT_DIR"
pg_dump -Fc "$DB_NAME" | gzip -c > "$FILE"

# keep only the last 14 days
find "$OUT_DIR" -type f -name "${DB_NAME}_*.sql.gz" -mtime +14 -delete
```

*Lines of code:* 15  
*Execution time:* ~12 seconds on a 2 GHz Core i5  
*Cron entry:* `30 2 * * * /home/automation/backup-db.sh >> /home/automation/logs/backup.log 2>&1`

The script does **exactly one thing**—dump, compress, prune. No external libraries, no configuration files, no secrets in the repo (the DB password lives in `~/.pgpass` with `chmod 600`).

---

## 3. Chain tiny jobs together with a free workflow engine

When a job needs a conditional step (e.g., “only push to Slack if the backup size > 50 MB”), I add a **GitHub Actions** workflow:

```yaml
name: Notify on large backup
on:
  schedule:
    - cron: '35 2 * * *'   # runs 5 min after the backup cron
jobs:
  check-size:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Find latest backup
        id: latest
        run: |
          FILE=$(ls -t /mnt/backups/db/prod_*.sql.gz | head -1)
          SIZE=$(stat -c%s "$FILE")
          echo "file=$FILE" >> $GITHUB_OUTPUT
          echo "size=$SIZE" >> $GITHUB_OUTPUT
      - name: Send Slack alert
        if: ${{ steps.latest.outputs.size > 52428800 }}
        uses: slackapi/slack-github-action@v1.23.0
        with:
          channel-id: ${{ secrets.SLACK_CHANNEL }}
          slack-message: "⚠️ Backup *${{ steps.latest.outputs.file }}* is ${{ steps.latest.outputs.size }} bytes"
        env:
          SLACK_BOT_TOKEN: ${{ secrets.SLACK_BOT_TOKEN }}
```

*Cost:* 0 USD (2 000 min/month free, this workflow uses ~1 min).  
*Latency:* < 30 seconds from backup finish to Slack message.

---

## 4. Keep secrets out of source control

- **GitHub Actions** → repository *Settings → Secrets* (encrypted at rest).  
- **Local cron** → `~/.pgpass`, `~/.ssh/config`, or a `.env` file read with `source` (chmod 600).  
- **n8n** → built‑in credentials store (encrypted with a master key you generate once).

I never hard‑code API keys, DB passwords, or webhook URLs in any script.

---

## 5. Monitor without a paid observability platform

| Tool | What it gives you | Setup time |
|------|-------------------|------------|
| **Healthchecks.io (free tier)** | HTTP “ping” endpoint; alerts via email/Telegram if a cron job misses its schedule | 5 min |
| **Prometheus + Grafana on the same Pi** | Time‑series metrics, dashboards, alert rules | 30 min (Docker compose) |
| **Simple log tail + `grep`** | Immediate visibility for low‑volume jobs | 0 min |

For the backup script I add a one‑liner at the end:

```bash
curl -fsS --retry 3 "https://hc-ping.com/<YOUR_UUID>" >/dev/null
```

If the ping doesn’t arrive within the 6‑hour window I set, Healthchecks emails me. No dashboard, no agents, just a single HTTP request.

---

## 6. The honest limitation

**Reliability hinges on the machine staying powered and online.**  
My closet laptop once lost Wi‑Fi for three days after a router firmware update, and the backups simply didn’t run. A paid managed service would have spun up a fresh runner automatically. With zero‑cost automation you accept that you are the *sole* operator of the infrastructure—hardware failures, OS updates
