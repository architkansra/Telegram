# Zero-cost automation

# Zero-Cost Automation: How I Run Scheduled Workflows Without Paying for SaaS

I automate repetitive tasks because I hate doing the same thing twice. Most automation platforms charge monthly fees the moment you exceed a handful of runs, so I built a stack that costs nothing per month. It relies on self-hosted software, free CI minutes, and hardware I already own.

Here is the exact setup I use, including the one trade-off I accept.

## The rule I follow

I only automate a task if it repeats at least once a week and takes more than five minutes per occurrence. If the automation breaks, I need to know about it within an hour. That second rule is why every workflow in this stack sends an alert when it fails.

## My zero-cost stack

- **n8n** self-hosted via Docker on an old laptop. It handles visual workflows: trigger, transform, send.
- **Python 3** with `requests` and `BeautifulSoup` for custom scrapers and API glue where n8n is overkill.
- **GitHub Actions** for scheduled execution when I cannot leave a machine running.
- **Telegram Bot API** for notifications. It is free, requires no credit card, and works on mobile and desktop.
- **rclone** for syncing files to free storage tiers without manual drag-and-drop.

## Concrete example: page-change monitor with Telegram alert

I needed to know when a specific public page changed without checking it manually every morning. Here is how I built it.

### Step 1: Create the Telegram bot

Open Telegram, message @BotFather, and run `/newbot`. Save the bot token. Then message your new bot once so it has a chat ID. To find the chat ID, call this endpoint in your browser:

```
https://api.telegram.org/bot<YOUR_TOKEN>/getUpdates
```

Look for the `"chat":{"id":...}` value. Save that number.

### Step 2: Write the monitor script

I named the file `monitor.py`. It fetches a target URL, hashes the visible text, and compares it to a stored hash. If the hash changed, it sends a Telegram message.

```python
import hashlib
import os
import requests
from bs4 import BeautifulSoup

STATE_FILE = "state.txt"
TARGET_URL = os.environ.get("TARGET_URL")
BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

def get_page_hash():
    response = requests.get(TARGET_URL, timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    text = soup.get_text(separator=" ", strip=True)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def send_telegram(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message}
    requests.post(url, json=payload, timeout=30)

def main():
    current_hash = get_page_hash()

    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r") as f:
            previous_hash = f.read().strip()
    else:
        previous_hash = ""

    if current_hash != previous_hash:
        send_telegram(f"Page changed: {TARGET_URL}")
        with open(STATE_FILE, "w") as f:
            f.write(current_hash)

if __name__ == "__main__":
    main()
```

### Step 3: Schedule it with GitHub Actions

I created `.github/workflows/monitor.yml` in a private repository. GitHub Actions gives free minutes for private repos, which is enough for a daily
