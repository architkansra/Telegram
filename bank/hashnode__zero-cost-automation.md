# Zero-cost automation

# Building Zero-Cost Automation Pipelines That Actually Run

I stopped paying for automation when my monthly SaaS bill hit $89 for three simple workflows. That was the moment I rebuilt everything using only free tiers and self-hosted tools. The result is zero monthly cost, but it is not zero effort. Here is exactly how I did it, what I pay for, and where it breaks.

## The stack I actually use

I run four layers. None of them require a credit card.

**n8n** — Self-hosted via Docker on an old laptop that sits on my desk. It handles the workflow logic: triggers, conditions, and HTTP requests. I expose it locally through Tailscale so I can reach it from outside my network without opening ports on my router.

**Google Apps Script** — Free with a Google account. I use it for lightweight triggers that n8n cannot reach directly, such as watching a Google Sheet for new rows and pushing a webhook to n8n.

**GitHub Actions** — Free tier gives 2,000 minutes per month for private repositories. I use it for scheduled scripts that run on GitHub’s infrastructure instead of my own hardware, such as checking a website for changes once per hour and sending a Telegram message if something differs.

**Telegram Bot API** — Completely free. It is my notification layer. I created a bot with @BotFather, grabbed the token, and use it to send alerts from any script or workflow.

## A concrete example: price monitor

I wanted to know when a specific product drops below a target price without checking the site manually. Here is the exact flow.

**Step 1: Write the checker.**  
A Python script uses `requests` and `BeautifulSoup` to fetch the product page, parse the price element, and compare it to my target. If the price is lower, it sends a POST request to a Telegram webhook URL.

```python
import requests
from bs4 import BeautifulSoup

URL = "https://example-shop.com/product-page"
TARGET = 45.00
TELEGRAM_URL = "https://api.telegram.org/bot<TOKEN>/sendMessage"
CHAT_ID = "<MY_CHAT_ID>"

html = requests.get(URL, timeout=15).text
soup = BeautifulSoup(html, "html.parser")
price_text = soup.select_one(".price").get_text(strip=True)
price = float(price_text.replace("$", "").replace(",", ""))

if price <= TARGET:
    payload = {
        "chat_id": CHAT_ID,
        "text": f"Price dropped to ${price}! {URL}"
    }
    requests.post(TELEGRAM_URL, json=payload, timeout=10)
```

**Step 2: Schedule it for free.**  
I pushed the script to a private GitHub repository and added a `.github/workflows/price-check.yml` file:

```yaml
name: Price Check
on:
  schedule:
    - cron: '0 */6 * * *'  # every six hours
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
        run: pip install requests beautifulsoup4
      - name: Run checker
        env:
          TELEGRAM_TOKEN: ${{ secrets.TELEGRAM_TOKEN }}
          CHAT_ID: ${{ secrets.CHAT_ID }}
        run: python check_price.py
```

I stored the Telegram token and chat ID as GitHub repository secrets so they never appear in the code.

**Step 3: Verify it works.**  
I triggered the workflow
