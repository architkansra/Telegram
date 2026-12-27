# Zero-cost automation

# Zero-Cost Automation: My Free-Tier Stack for Repetitive Work

I used to spend forty minutes every week copying rows from one spreadsheet into another and emailing the result to three people. It was boring, error-prone, and entirely predictable. Predictable tasks are the best candidates for automation, so I replaced that manual routine with a pipeline that costs nothing to run.

Here is the stack I actually use, the exact workflow I built, and the one trade-off you should accept before you start.

## The tools I rely on

I do not pay for automation software. My setup combines three layers:

1. **GitHub Actions** for scheduled execution. It provides free build minutes for public repositories and a smaller free allotment for private ones. I use it as the timer and runner.
2. **Google Apps Script** for reading and writing Google Sheets without maintaining a server. The quotas are generous enough for personal and small-team volume.
3. **n8n self-hosted** for visual workflow logic when I need to connect more than two services. Running it on hardware I already own keeps the software cost at zero.

I also use the Telegram Bot API for notifications because it is free and does not require an email delivery service.

## A concrete automation I run

I monitor a product page for price changes. When the price drops below a threshold, I get a message on my phone. The entire stack runs on free tiers.

### Step 1: Write the checker script

I created a Python script called `check_price.py`. It uses `requests` to fetch the page and `BeautifulSoup` to find the price element.

```python
import requests
from bs4 import BeautifulSoup
import os

URL = os.environ["TARGET_URL"]
THRESHOLD = float(os.environ["PRICE_THRESHOLD"])
BOT_TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

def check():
    response = requests.get(URL, timeout=15)
    soup = BeautifulSoup(response.text, "html.parser")
    price_text = soup.select_one(".price").get_text(strip=True)
    price = float(price_text.replace("$", "").replace(",", ""))

    if price <= THRESHOLD:
        message = f"Price dropped to ${price}: {URL}"
        requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
            data={"chat_id": CHAT_ID, "text": message},
        )

if __name__ == "__main__":
    check()
```

### Step 2: Add the schedule

I added a GitHub Actions workflow at `.github/workflows/price-check.yml`:

```yaml
name: Price Check

on:
  schedule:
    - cron: '0 */6 * * *'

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
          TARGET_URL: ${{ secrets.TARGET_URL }}
          PRICE_THRESHOLD: ${{ secrets.PRICE_THRESHOLD }}
          TELEGRAM_TOKEN: ${{ secrets.TELEGRAM_TOKEN }}
          TELEGRAM_CHAT_ID: ${{ secrets.TELEGRAM_CHAT_ID }}
        run: python check_price.py
```

This runs every six hours. I store the URL, threshold, and credentials in GitHub repository secrets so they never appear in the code.

### Step 3: Handle the output

If the script finds a qualifying price, Telegram sends me a message. If nothing happens, the workflow finishes silently and costs zero minutes
