# Zero-cost automation

# Zero-Cost Automation: My Self-Hosted Stack

I stopped paying for monthly automation fees after I added up the cost of three separate "starter" plans and realized they were doing things a shell script could handle. I rebuilt my recurring tasks using only free tiers and self-hosted open-source tools. The stack runs on hardware I already own, and my monthly spend is exactly zero.

Here is how it is put together, with the exact tools, commands, and trade-offs I live with.

## The core tools

I rely on four pieces of infrastructure. None of them require a credit card to keep running.

**n8n (self-hosted)**  
I run n8n in a Docker container on an old Intel NUC. It handles the visual workflow logic: when a webhook fires, wait ten minutes, then send an HTTP request. Because I self-host, there is no task limit and no per-execution fee. The only cost is the electricity the NUC already draws for other things.

**Python 3 with cron**  
For anything that needs conditional logic beyond drag-and-drop nodes, I write a Python script and schedule it with cron. I use the `requests` library for HTTP calls and `sqlite3` to store small state files locally so the script remembers what it did last time.

**GitHub Actions**  
I use scheduled workflows for jobs that do not need to live on my home server. A `.yml` file in a private repository runs on GitHub's runners. Free accounts get a generous monthly minute allotment, which is more than enough for a once-daily check.

**Google Apps Script**  
When I need to write data to a spreadsheet without maintaining a database, I deploy a web app via Apps Script. It accepts POST requests from n8n or Python and appends rows to a Google Sheet. The execution quota resets daily and has never blocked my personal volume.

## A concrete example: price-change monitor

I track one vendor's pricing page for a tool I use. Instead of checking manually, I run this zero-cost loop:

1. **Trigger:** A cron job on my server runs the Python script every 15 minutes.
2. **Fetch:** The script requests the vendor page and extracts the price string with BeautifulSoup.
3. **Compare:** It reads the last known price from `state.json`. If the value changed, it continues; otherwise it exits.
4. **Notify:** It sends a Telegram message using the Bot API (`https://api.telegram.org/bot<TOKEN>/sendMessage`) and logs the old and new price to a Google Sheet via an Apps Script webhook.
5. **Persist:** It updates `state.json` with the new price.

The Python snippet looks like this:

```python
import requests
import json
import os

URL = "https://example-vendor.com/pricing"
STATE_FILE = "state.json"
TELEGRAM_URL = "https://api.telegram.org/bot<BOT_TOKEN>/sendMessage"
CHAT_ID = "<CHAT_ID>"

def get_price():
    html = requests.get(URL, timeout=10).text
    # Simplified extraction; adjust selector for the real page
    start = html.find("$")
    return html[start:start+6]

def main():
    current_price = get_price()
    
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE) as f:
            old_price = json.load(f).get("price")
    else:
        old_price = None

    if current_price != old_price:
        requests.post(TELEGRAM_URL, json={
            "chat_id": CHAT_ID,
            "text": f"Price changed: {old_price} -> {current_price}"
        })
        # Also push to Google Sheet via Apps
