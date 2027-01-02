# Zero-cost automation

# Zero-Cost Automation: Running Workflows Without a Monthly Bill

I stopped paying for automation when my monthly bill hit $47 for a workflow that took three minutes to run. It scraped a public page, compared two numbers, and sent me an email if they diverged. The logic fit in twenty lines of Python. The cost did not fit my budget. I moved it to a script on a machine I already owned, and the bill went to zero. It has stayed there since.

Zero-cost automation does not mean free trials that expire. It means tools and infrastructure where the ongoing cost is literally zero dollars, not "free for the first month." After hardware you already own, the only expense is time.

## What zero-cost actually means

I divide zero-cost automation into three categories.

**Self-hosted open source.** Software you install on hardware you control. n8n is my primary example. I run it in a Docker container on an old laptop that functions as a home server. The software license costs nothing. Electricity and hardware depreciation are sunk costs I already incur.

**Generous permanent free tiers.** Services that offer a free plan without requiring a credit card and without an expiration date. GitHub Actions provides free build minutes for public repositories. Google Apps Script runs scripts tied to a Google account at no charge. The Telegram Bot API is free to use.

**Scripts on existing infrastructure.** A Python file executed by cron on Linux or Task Scheduler on Windows. If the computer is already running, the marginal cost of another scheduled task is zero.

## The stack I use

These are the specific tools in my rotation:

- **n8n (self-hosted):** Visual workflow builder. I use it for multi-step processes that involve conditional logic, such as "if a form submission contains an invoice, save the attachment to Google Drive and message me on Telegram." Self-hosting removes the per-execution pricing.
- **Python + cron:** For scraping, file manipulation, and data transformation. A script with `requests` and `BeautifulSoup` handles most web-based tasks. Cron runs it on a schedule without me touching it.
- **GitHub Actions:** For code-triggered automation. I use it to run checks on repositories and to execute small scripts on a schedule using `schedule` events. The free tier covers my volume.
- **Google Apps Script:** For anything inside the Google ecosystem. I use it to move Gmail attachments to Drive and to update Sheets based on calendar events. It runs on Google's servers, so I do not manage uptime.
- **Telegram Bot API:** For notifications. I created a bot with BotFather, saved the token, and send messages via HTTP POST. It replaces paid SMS or push notification services.

## A concrete example: price monitoring

Here is a workflow I run for $0.

**Step 1:** Write a Python script that fetches a product page, extracts the price with a CSS selector, and compares it to a value stored in a local JSON file.

```python
import requests
from bs4 import BeautifulSoup
import json

URL = "https://example.com/product"
STATE_FILE = "price_state.json"
BOT_TOKEN = "123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11"
CHAT_ID = "987654321"

def get_price():
    html = requests.get(URL, timeout=10).text
    soup = BeautifulSoup(html, "html.parser")
    price_text = soup.select_one(".price").get_text(strip=True)
    return float(price_text.replace("$", "").replace(",", ""))

def load_state():
    try:
        with open(STATE_FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return {"
