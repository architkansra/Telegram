# Zero-cost automation

# Zero-Cost Automation: The Stack I Use to Run Scripts for Free

I stopped paying for automation when I realized my monthly SaaS bill was $47 for a script that ran once a day. The script checked a webpage, parsed a table, and sent me a message if a row changed. It took 45 seconds to execute. I was paying for 24/7 server uptime to run a task that consumed less than ten minutes of compute per month.

Zero-cost automation means no subscription, no credit card on file, and no trial that converts to a paid plan after fourteen days. It means using free tiers that remain free indefinitely, provided you stay inside their limits. Here is the exact stack I use, the workflow I built with it, and the one trade-off you have to accept.

## The tools

I rely on three tools that cost nothing:

- **GitHub Actions**: Free for public repositories. You get 2,000 minutes of compute per month. Each of my automation jobs runs for under a minute, so I can trigger them hundreds of times before hitting the cap.
- **Python 3**: Installed on the GitHub-hosted runner. I use `requests` for HTTP calls and `beautifulsoup4` for parsing HTML. Both are free and pre-available or installable via `pip`.
- **Discord webhooks**: Free outgoing messages. I use them as a notification destination because they require no authentication beyond a URL, and they work from any environment that can make a POST request.

If you prefer email over chat, you can swap Discord for a Gmail account and `smtplib`, or for a Telegram bot token. The pattern stays the same.

## The workflow: monitoring a page for changes

I built this to watch a public pricing page. When the page content changes, I get a ping. Here is the exact sequence.

### Step 1: Write the script

I keep the script in the repository under `scripts/monitor.py`. It fetches the target URL, hashes the relevant section of HTML, compares it to the last known hash stored in a small JSON file, and sends a webhook if they differ.

```python
import os
import json
import hashlib
import requests
from bs4 import BeautifulSoup

URL = "https://example.com/pricing"
STATE_FILE = "state.json"
WEBHOOK_URL = os.environ["DISCORD_WEBHOOK_URL"]

def get_content():
    response = requests.get(URL, timeout=15)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    target = soup.select_one(".pricing-table")
    return target.get_text(strip=True) if target else response.text

def load_state():
    if not os.path.exists(STATE_FILE):
        return {"hash": None}
    with open(STATE_FILE, "r") as f:
        return json.load(f)

def save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f)

def send_alert(message):
    requests.post(WEBHOOK_URL, json={"content": message}, timeout=10)

def main():
    content = get_content()
    current_hash = hashlib.sha256(content.encode("utf-8")).hexdigest()
    state = load_state()

    if state["hash"] is None:
        state["hash"] = current_hash
        save_state(state)
        return

    if current_hash != state["hash"]:
        send_alert(f"Change detected on {URL}")
        state["hash"] = current_hash
        save_state(state)

if __name__ == "__main__":
    main()
```

The script is 50 lines. It stores state in the repository so the next run knows what
