# Zero-cost automation

# Zero-Cost Automation: Building Production Workflows Without Paying for Tools

I've spent the last three years automating everything from client reporting to infrastructure monitoring without spending a dollar on automation platforms. No Zapier subscriptions. No n8n cloud. No Make.com bills. Just cron, shell scripts, GitHub Actions, and a handful of free tiers used strategically.

Here's the stack that actually works in production.

## The Core Philosophy

**Automation is just code that runs on a schedule.** Every paid platform wraps this in a UI and charges you for the scheduler, the logger, and the retry logic. You can replicate all three with tools you already have.

My rule: if I can't run it locally with a single command, I don't automate it yet. This forces me to write portable, debuggable scripts instead of platform-specific workflows.

## The Stack (Total Monthly Cost: $0)

| Component | Purpose | Free Tier Limits |
|-----------|---------|------------------|
| GitHub Actions | Scheduled runs, webhooks, CI/CD | 2,000 minutes/month (private repos) |
| Cron (VPS/server) | High-frequency or long-running jobs | Unlimited |
| SQLite + Litestream | Stateful data, backups | Unlimited |
| Healthchecks.io | Dead man's switch monitoring | 20 checks free |
| Telegram Bot API / Discord webhooks | Alerts & notifications | Unlimited |
| rclone | File sync to any cloud | Unlimited |

I run a $5/month Hetzner VPS for the cron jobs and SQLite persistence. That's infrastructure, not automation tooling. If you already have a server, the marginal cost is zero.

## Pattern 1: Scheduled Data Pulls (GitHub Actions)

Most "zaps" are just: hit an API → transform → write somewhere. GitHub Actions handles this beautifully.

```yaml
# .github/workflows/daily-stripe-sync.yml
name: Daily Stripe Sync
on:
  schedule:
    - cron: '0 6 * * *'  # 6 AM UTC daily
  workflow_dispatch:  # manual trigger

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
        run: pip install -r requirements.txt
        
      - name: Run sync
        env:
          STRIPE_SECRET_KEY: ${{ secrets.STRIPE_SECRET_KEY }}
          DATABASE_URL: ${{ secrets.DATABASE_URL }}
        run: python scripts/stripe_sync.py
        
      - name: Notify on failure
        if: failure()
        run: |
          curl -X POST "https://api.telegram.org/bot${{ secrets.TG_BOT_TOKEN }}/sendMessage" \
            -d chat_id="${{ secrets.TG_CHAT_ID }}" \
            -d text="❌ Stripe sync failed: ${{ github.server_url }}/${{ github.repository }}/actions/runs/${{ github.run_id }}"
```

**Why this works:** 15-minute timeout prevents runaway jobs. Secrets stay out of logs. Manual trigger lets me re-run without waiting for cron. The failure notification uses a raw Telegram API call—no extra action needed.

**Real constraint:** 2,000 minutes/month sounds generous until you have 15 workflows running daily. I consolidate: one workflow per *data source*, not per destination. Stripe → (Postgres + BigQuery + CSV export) runs in one 3-minute job.

## Pattern 2: High-Frequency / Long-Running Jobs (Cron + systemd)

GitHub Actions chokes on jobs that run every 5 minutes or take 45 minutes. Cron on a VPS handles both.

```bash
# /etc/cron.d/automation
# Every 5 minutes: check for stuck orders
*/5 * * * * automation /home/automation/scripts/check_stuck_orders.sh >> /var/log/automation/stuck_orders.log 2>&1

# Daily at 2 AM: heavy ML feature recomputation
0 2 * * * automation /home/automation/scripts/recompute_features.sh >> /var/log/automation/features.log 2>&1
```

Each script is a standalone executable with a shebang. No virtual environments in cron—use `uv` or compile with PyInstaller/Nuitka, or just `#!/usr/bin/env python3` with system packages.

**The systemd service for resilience:**

```ini
# /etc/systemd/system/automation-watchdog.service
[Unit]
Description=Restart failed automation scripts
After=network.target

[Service]
Type=oneshot
ExecStart=/home/automation/scripts/watchdog.sh
User=automation

[Install]
WantedBy=multi-user.target
```

```bash
# /home/automation/scripts/watchdog.sh
#!/bin/bash
# Runs every minute via systemd timer
# Checks if critical cron jobs produced output recently

MAX_AGE_MINUTES=10
LOG_DIR="/var/log/automation"

for log in stuck_orders.log features.log; do
  if [ -f "$LOG_DIR/$log" ]; then
    AGE=$(( ($(date +%s) - $(stat -c %Y "$LOG_DIR/$log")) / 60 ))
    if [ $AGE -gt $MAX_AGE_MINUTES ]; then
      curl -s -X POST "https://api.telegram.org/bot$TG_BOT_TOKEN/sendMessage" \
        -d chat_id="$TG_CHAT_ID" \
        -d text="⚠️ $log hasn't updated in $AGE minutes"
    fi
  fi
done
```

Pair with a systemd timer (`OnCalendar=*-*-* *:*:00`) for minute-level watchdog checks without cron overhead.

## Pattern 3: Stateful Automation (SQLite + Litestream)

Most automations need memory: "have I processed this ID?", "what was the last cursor?", "how many retries?". JSON files break. Redis costs money. SQLite survives reboots and costs nothing.

```python
# scripts/stripe_sync.py
import sqlite3
import os
from contextlib import contextmanager

DB_PATH = os.getenv("DB_PATH", "/data/automation.db")

@contextmanager
def db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA busy_timeout=5000")
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()

def init_schema():
    with db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS stripe_sync_state (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS processed_events (
                event_id TEXT PRIMARY KEY,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
