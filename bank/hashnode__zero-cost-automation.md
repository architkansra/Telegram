# Zero-cost automation

# Zero-Cost Automation: The Free Stack I Use to Run Online Tasks

I run a set of automated tasks that checks prices, parses feeds, and sends alerts every morning. It costs me nothing. The entire stack runs on free tiers and open-source tools, and I have not paid for an automation subscription in years.

Here is exactly how it is built, what it costs, and where it falls short.

## The Stack

I use four pieces. None require a credit card to start.

- **GitHub Actions** for scheduling and running scripts. Public repositories get unlimited free minutes; private repositories get 2,000 minutes per month.
- **Python** for the actual logic. I write small scripts using `requests` and `BeautifulSoup` to fetch pages and extract data.
- **Google Apps Script** as a lightweight database and logger. It is free with a Google account and can receive HTTP POST requests.
- **Discord webhooks** for notifications. A webhook URL is free and posts messages to a channel I already use.

That is the whole stack. No Zapier, no Make, no paid cron service.

## A Concrete Workflow

I will describe one workflow I actually run. It monitors a product page and sends a Discord alert when the price drops below a threshold.

**Step 1: Write the Python script**

I save this as `monitor.py` in a private GitHub repository:

```python
import os
import requests
from bs4 import BeautifulSoup

URL = os.getenv("TARGET_URL")
WEBHOOK = os.getenv("DISCORD_WEBHOOK")
THRESHOLD = float(os.getenv("PRICE_THRESHOLD", "50.00"))

response = requests.get(URL, timeout=30)
soup = BeautifulSoup(response.text, "html.parser")

# Adjust the selector to match the site you are watching
price_element = soup.select_one(".price")
if not price_element:
    raise SystemExit("Could not find price element")

price_text = price_element.get_text(strip=True).replace("$", "").replace(",", "")
price = float(price_text)

if price <= THRESHOLD:
    payload = {
        "content": f"Price alert: ${price} is at or below your ${THRESHOLD} threshold. {URL}"
    }
    requests.post(WEBHOOK, json=payload, timeout=30)
```

**Step 2: Add secrets**

In the GitHub repository settings, under Secrets and variables > Actions, I add three repository secrets:
- `TARGET_URL`: the page to monitor
- `DISCORD_WEBHOOK`: the Discord webhook URL
- `PRICE_THRESHOLD`: for example, `75.00`

**Step 3: Create the workflow file**

I create `.github/workflows/monitor.yml`:

```yaml
name: Price Monitor

on:
  schedule:
    - cron: '*/30 * * * *'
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
        run: pip install requests beautifulsoup4
      - name: Run monitor
        env:
          TARGET_URL: ${{ secrets.TARGET_URL }}
          DISCORD_WEBHOOK: ${{ secrets.DISCORD_WEBHOOK }}
          PRICE_THRESHOLD: ${{ secrets.PRICE_THRESHOLD }}
        run: python monitor.py
```

The cron expression `*/30 * * * *` means the script runs every thirty minutes. I can also trigger it manually from the GitHub Actions tab with `workflow_dispatch`.

**
