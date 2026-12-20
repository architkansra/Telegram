# Zero-cost automation

# I Automate My Side Projects for $0: A Practical Stack

The first automation I built was a price checker that ran on my laptop. It worked until I closed the lid. After that, I moved everything to free-tier cloud services and self-hosted tools, and I haven't paid for automation infrastructure since.

Here is the stack I actually use, the exact workflow I run, and where it falls short.

## The zero-cost stack

I combine three layers:

1. **GitHub Actions** — scheduled jobs and CI/CD. Free accounts get 2,000 minutes per month.
2. **n8n (self-hosted)** — visual workflow automation for connecting apps without writing glue code. I run it on a $5 VPS, but the same instance can run on a Raspberry Pi or an old laptop at home for effectively zero marginal cost.
3. **Telegram Bot API** — free notifications and alerts. No subscription, no per-message fees.

That combination covers scheduling, logic, and delivery without a credit card.

## A concrete example: uptime monitoring with alerts

I monitor a few small websites and APIs. If one returns a non-200 status, I get a Telegram message within minutes. The whole thing costs $0.

### Step 1: Create the bot
I message @BotFather on Telegram, run `/newbot`, pick a name, and save the API token. Then I message the new bot once and visit `https://api.telegram.org/bot<TOKEN>/getUpdates` to find my chat ID.

### Step 2: Write the checker script
I keep a file called `check.py` in a private GitHub repository:

```python
import os
import requests
import sys

URLS = os.environ.get("MONITOR_URLS", "").split(",")
BOT_TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

failed = []
for url in URLS:
    try:
        r = requests.get(url, timeout=10)
        if r.status_code != 200:
            failed.append(f"{url} returned {r.status_code}")
    except Exception as e:
        failed.append(f"{url} unreachable: {e}")

if failed:
    text = "🚨 Uptime alert:\n" + "\n".join(failed)
    requests.post(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        data={"chat_id": CHAT_ID, "text": text},
    )
    sys.exit(1)
```

### Step 3: Add the GitHub Actions workflow
I create `.github/workflows/uptime.yml`:

```yaml
name: Uptime Monitor
on:
  schedule:
    - cron: '*/15 * * * *'
  workflow_dispatch:

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: pip install requests
      - name: Run monitor
        env:
          MONITOR_URLS: ${{ secrets.MONITOR_URLS }}
          TELEGRAM_TOKEN: ${{ secrets.TELEGRAM_TOKEN }}
          TELEGRAM_CHAT_ID: ${{ secrets.TELEGRAM_CHAT_ID }}
        run: python check.py
```

I add the three secrets in the repository settings: `MONITOR_URLS` (comma-separated), `TELEGRAM_TOKEN`, and `TELEGRAM_CHAT_ID`.

### Step 4: Verify the math
A job that runs every 15 minutes executes 96 times per day.
