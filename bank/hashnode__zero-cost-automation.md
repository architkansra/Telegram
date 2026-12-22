# Zero-cost automation

# Zero-Cost Automation: How I Run Workflows Without Paying a Subscription

I stopped paying for automation tools. Not because I object to subscriptions, but because most of what I need to automate costs nothing if you are willing to spend time instead of money. Over the last few years I have moved every repeatable task off paid platforms and onto free tiers, open-source software, and scripts I host myself. The result is a stack that costs exactly zero dollars per month, though it costs me a few hours of maintenance here and there.

## What zero-cost actually means

Zero-cost automation does not mean zero-effort automation. It means you pay with setup time, debugging time, and your own server resources instead of a monthly credit-card charge. When something breaks, there is no support ticket to open. You are the developer, the DevOps engineer, and the customer-service department.

The trade-off I accept is reliability versus price. A paid service usually handles uptime, rate limits, and API changes for you. A free tier or self-hosted tool makes those problems yours. I am okay with that for personal workflows and low-volume business tasks. I am not okay with it for mission-critical client infrastructure, which is where I draw the line.

## The tools I use

These are the specific tools in my stack. All have permanent free tiers or are completely open-source.

- **GitHub Actions**: 2,000 free minutes per month for private repositories, unlimited for public repositories. I use it to run scripts on a schedule without maintaining a server.
- **Google Apps Script**: Completely free with a Google account. It runs JavaScript in Google’s cloud and can read/write Sheets, send email, and interact with Gmail.
- **n8n (self-hosted)**: Source-available workflow automation. I run it on a $5 VPS using Docker. The community version is free; the cloud version is not.
- **Python**: Standard library plus `requests` and `beautifulsoup4` for scraping and API work.
- **Cron**: Built into Linux. I use it on the same VPS that runs n8n for jobs that do not need a visual workflow builder.
- **Discord webhooks and Telegram bots**: Free notification endpoints. I send alerts to myself instead of paying for SMS or push services.

## A concrete automation I run every day

I monitor a product page for price changes and post a message to a private Discord channel when the price drops. Here is the exact flow.

### Step 1: Write the checker script

I keep a file called `check_price.py` in a private GitHub repository.

```python
import os
import requests
from bs4 import BeautifulSoup

URL = os.environ["TARGET_URL"]
SELECTOR = os.environ["PRICE_SELECTOR"]
WEBHOOK = os.environ["DISCORD_WEBHOOK"]

headers = {"User-Agent": "Mozilla/5.0 (compatible; PriceBot/1.0)"}
response = requests.get(URL, headers=headers, timeout=15)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")
price_element = soup.select_one(SELECTOR)

if not price_element:
    raise SystemExit("Could not find price element on the page.")

current_price = price_element.get_text(strip=True)
state_file = "last_price.txt"

try:
    with open(state_file, "r") as f:
        last_price = f.read().strip()
except FileNotFoundError:
    last_price = None

if current_price != last_price:
    payload = {
        "content": f"Price changed: {last_price} → {current_price}\n{URL}"
    }
    requests.post(WEBHOOK, json=payload, timeout=10)
    with open(state_file,
