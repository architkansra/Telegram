# Zero-cost automation

# Building an Automated Data and Publishing Pipeline on a $0 Budget

When I started setting up background automations for online income streams, my biggest operational expense was the automation layer itself. Platforms like Zapier or Make look cheap on paper, but the moment you schedule multi-step tasks running every hour, you blow through free tiers in days. Paying $30 to $80 per month for basic webhooks and cron triggers before a project generates reliable revenue makes no financial sense.

I moved my entire automation architecture to a zero-cost stack using standard developer infrastructure. It runs scheduled data fetching, content transformation, state storage, and publishing without costing a single cent. 

Here is the exact architecture, the tools I use, and how to build it.

---

## The Zero-Cost Architecture

The setup relies on four components, all operating within permanent free tiers:

1. **Compute and Scheduler:** GitHub Actions (2,000 free minutes per month on private repositories, unlimited on public repositories).
2. **Execution Script:** Python.
3. **State Storage:** GitHub Repository flat files (JSON/SQLite) or Supabase's free PostgreSQL tier.
4. **Monitoring and Alerts:** Telegram Bot API.

For batch workflows—such as compiling market metrics, generating summaries, scraping structured feeds, or syndicating content—you do not need a constantly running server. You need an environment that wakes up, executes a script, commits state, notifies you, and terminates.

---

## Step 1: Writing the Core Logic in Python

Keep scripts decoupled from the environment. The script should read environment variables for credentials, fetch the required input data, process it, and output the result.

Here is a minimal pattern I use for fetching an RSS feed, parsing new items, and sending an alert via Telegram:

```python
import os
import json
import requests
import xml.etree.ElementTree as ET

TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
STATE_FILE = "processed_ids.json"

def send_alert(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": TELEGRAM_CHAT_ID, "text": message, "parse_mode": "Markdown"}
    requests.post(url, json=payload, timeout=10)

def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r") as f:
            return set(json.load(f))
    return set()

def save_state(processed_ids):
    with open(STATE_FILE, "w") as f:
        json.dump(list(processed_ids), f)

def run():
    processed_ids = load_state()
    feed_url = "https://example.com/feed
