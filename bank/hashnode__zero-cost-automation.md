# Zero-cost automation

# Zero-Cost Automation: Running Scheduled Tasks Without Paying for a Service

I stopped paying for automation when I realized my server was already idle eight hours a day. Instead of subscribing to a workflow platform, I wrote a shell script, scheduled it with cron, and routed alerts through a free SMTP relay. It has run without interruption for three years.

Here is the exact setup I use, with the tools, commands, and trade-offs.

## The core stack

Everything below costs zero dollars. It assumes you have access to a Linux machine—either a VPS you already pay for, a Raspberry Pi, or a GitHub Actions runner.

- **Bash** for glue logic
- **cron** for scheduling
- **Python 3** for anything Bash cannot handle cleanly
- **curl** and **jq** for API calls
- **msmtp** or **Postfix** for email relay
- **GitHub Actions** as a free cloud scheduler if you do not want to leave a machine on

## Step 1: Write the script

I automate database backups. The script dumps a SQLite database, compresses it, uploads it to an S3-compatible bucket, and emails me if anything fails.

```bash
#!/bin/bash
set -euo pipefail

DB="/var/lib/myapp/data.sqlite"
BACKUP_DIR="/tmp/backups"
BUCKET="s3://my-zero-cost-backups"
DATE=$(date +%Y-%m-%d_%H-%M-%S)
ARCHIVE="$BACKUP_DIR/db_$DATE.sqlite.gz"

mkdir -p "$BACKUP_DIR"

sqlite3 "$DB" ".backup '$DB.tmp'" 2>/dev/null || true
gzip -c "$DB.tmp" > "$ARCHIVE"
rm -f "$DB.tmp"

aws s3 cp "$ARCHIVE" "$BUCKET/" --quiet

echo "Backup completed: $ARCHIVE" | msmtp -t -a default alerts@example.com

rm -f "$ARCHIVE"
```

Key details:
- `set -euo pipefail` makes the script exit immediately on any error, which is how cron knows something broke.
- `sqlite3 .backup` creates a consistent snapshot without locking the application.
- `msmtp` is a lightweight SMTP client. I configure it once in `~/.msmtprc` with credentials for a free email relay (many providers offer a free tier for transactional mail).

## Step 2: Schedule it with cron

On the server, I run:

```bash
crontab -e
```

Then I add this line:

```cron
0 3 * * * /home/user/scripts/db_backup.sh >> /home/user/logs/backup.log 2>&1
```

This runs every day at 3:00 AM. Standard output and errors append to a log file so I can inspect failures later without receiving an email every morning.

To test the schedule immediately, I run the script manually first:

```bash
/home/user/scripts/db_backup.sh
```

If it returns exit code `0` and the file appears in the bucket, the cron entry is safe to enable.

## Step 3: Handle APIs without a paid connector

When I need to pull data from a web API instead of a local database, I use Python with only the standard library plus `requests` (installable via `pip install requests`).

Example: check a price endpoint and send a Telegram alert if it drops below a threshold.

```python
import json
import os
import requests

URL = "https://api.example.com/price"
THRESHOLD = 42.00
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]
BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]

response = requests.get(URL, timeout
