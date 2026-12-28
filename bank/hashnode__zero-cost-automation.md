# Zero-cost automation

# Zero-Cost Automation: How I Run Workflows Without Paying a Monthly Fee

I built my first automated workflow because I was tired of checking the same webpage every morning to see if a product was back in stock. I wrote a fifteen-line Python script, set it to run on a schedule, and had it send me a Telegram message when the page changed. It has run for years without me paying for a single automation platform.

Zero-cost automation means stitching together free tiers, self-hosted tools, and open-source software so that repetitive tasks run on their own. It does not mean using a "free trial" that expires after fourteen days. It means designing the system so the ongoing cost stays at zero.

## The stack I use

I rely on four categories of tools, and I keep the list short so I do not spend more time managing the automation than the task saves me.

**Scheduler and compute:** GitHub Actions. A repository can run workflows on a schedule, and the free minutes are more than enough for lightweight scripts that run once or twice a day. For heavier jobs, I run n8n on an old laptop at home and expose it through a local tunnel when I need a webhook.

**Glue between services:** Make.com free tier and Zapier free tier. I use Make.com when I need a visual builder and Zapier when I only need a simple two-step connection, such as sending a form submission to a spreadsheet. Both have monthly operation limits, so I only route high-value events through them.

**Scripting:** Python and Google Apps Script. Python lives in GitHub Actions for anything that needs an HTTP request or file parsing. Google Apps Script lives inside a Google Sheet or Google Doc and is ideal for moving data between Google services without leaving the ecosystem.

**Notifications:** Telegram Bot API and email. A Telegram bot is free to create, and sending messages to myself costs nothing. Email works as a fallback when I need a paper trail.

## A concrete workflow: stock monitoring

Here is the exact setup I use to monitor a product page and alert myself when the status changes.

**Step 1: Create a Telegram bot.**  
I message BotFather on Telegram, create a new bot, and save the API token. I then message the bot once so it knows my chat ID, which I retrieve through a simple `getUpdates` call.

**Step 2: Write the checker script.**  
The script uses Python with the `requests` library. It fetches the target page, looks for a specific string such as "Out of Stock," and compares it to the last known state saved in a small JSON file.

```python
import requests
import json
import os

URL = "https://example.com/product-page"
TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]
STATE_FILE = "state.json"

def send_message(text):
    requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        json={"chat_id": CHAT_ID, "text": text},
    )

def main():
    response = requests.get(URL, timeout=10)
    in_stock = "Out of Stock" not in response.text

    previous = None
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE) as f:
            previous = json.load(f).get("in_stock")

    if previous is None or previous != in_stock:
        status = "in stock" if in_stock else "out of stock"
        send_message(f"The product is now {status}.")

    with open(STATE_FILE, "w") as f:
        json.dump({"in_stock": in_stock}, f)

if __name__ == "__main__":
    main()
```

**Step 3: Store secrets.**  
I add `TELEGRAM
