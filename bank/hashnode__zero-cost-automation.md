# Zero-cost automation

# Zero-Cost Automation: My Setup

I stopped paying for automation tools. My personal stack runs entirely on free tiers, self-hosted scripts, and built-in platform quotas. It handles daily checks, sends notifications, and moves data between services without a monthly bill.

Here is how I built it, the exact tools I use, and where it breaks down.

## The core tools

I use three tools that cost nothing for personal volume:

- **GitHub Actions**: 2,000 free minutes per month for private repositories, unlimited for public ones. Each workflow job can run for up to six hours.
- **Python 3**: Runs inside the GitHub Actions Ubuntu runner. No server to maintain.
- **Telegram Bot API**: Free to send messages to private chats. No webhook server required if you use polling or simple HTTP requests.

These three cover scheduling, execution, and delivery. I do not pay for a VPS, a cron service, or a messaging platform.

## A concrete example: page-change monitor

I built a script that checks a specific webpage for updates and messages me on Telegram when the content changes. It runs once a day.

### Step 1: Create the Telegram bot

1. Open Telegram and search for @BotFather.
2. Send `/newbot` and follow the prompts to name your bot.
3. Copy the API token BotFather gives you.
4. Start a chat with your new bot and send it any message.
5. Visit `https://api.telegram.org/bot<YOUR_TOKEN>/getUpdates` in a browser.
6. Find the `"id"` inside the `"chat"` object. That is your chat ID.

Store both values. You will need them in the next step.

### Step 2: Write the Python script

Save this as `check_page.py` in your project folder:

```python
import os
import hashlib
import requests

URL = os.environ.get("TARGET_URL")
BOT_TOKEN = os.environ.get("TELEGRAM_TOKEN")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")
STATE_FILE = "last_hash.txt"

def fetch_hash():
    response = requests.get(URL, timeout=30)
    response.raise_for_status()
    return hashlib.sha256(response.content).hexdigest()

def load_last_hash():
    if not os.path.exists(STATE_FILE):
        return None
    with open(STATE_FILE, "r") as f:
        return f.read().strip()

def save_hash(current_hash):
    with open(STATE_FILE, "w") as f:
        f.write(current_hash)

def send_telegram(message):
    api_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "disable_web_page_preview": True
    }
    requests.post(api_url, json=payload, timeout=30)

def main():
    current_hash = fetch_hash()
    last_hash = load_last_hash()

    if last_hash is None:
        save_hash(current_hash)
        send_telegram(f"Monitoring started for {URL}")
        return

    if current_hash != last_hash:
        save_hash(current_hash)
        send_telegram(f"Change detected: {URL}")
    else:
        print("No change detected.")

if __name__ == "__main__":
    main()
```

The script stores a SHA-256 hash of the page in a small text file. If the hash differs from the previous run, it sends a Telegram alert.

### Step 3: Add the GitHub Actions workflow

Create `.github/workflows/monitor.yml`:

```yaml
name: Daily Page Monitor

on:
  schedule:
    - cron: '0 9 * *
