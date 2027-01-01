# Zero-cost automation

# Zero-Cost Automation: Tracking Prices with Python, GitHub Actions, and Telegram

I check the same product page every morning. It used to take two minutes. Now a script does it while I sleep, and I get a message on my phone only when the price drops. The entire stack costs nothing: no monthly subscription, no credit card, no free trial that expires.

Here is how I built it, and where it falls short.

## The tools

I use three pieces:

- **Python 3** with `requests` and `BeautifulSoup4` to fetch a webpage and extract the price.
- **GitHub Actions** to run the script on a schedule. Public repositories get unlimited free minutes; private repositories get a generous monthly allotment that is more than enough for a once-daily job.
- **Telegram Bot API** to send myself a notification. Creating a bot through @BotFather is free, and the API has no usage fee for personal volume.

I store the last known price in a small JSON file inside the repository so the script knows whether something actually changed.

## The script

The core logic is roughly thirty lines. It fetches the page, finds the element that contains the price, parses it into a number, compares it to the stored value, and sends a Telegram message if the new price is lower.

```python
import os
import json
import requests
from bs4 import BeautifulSoup

URL = os.environ["TARGET_URL"]
SELECTOR = os.environ.get("PRICE_SELECTOR", ".price")
STATE_FILE = "price_state.json"
BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

def get_price():
    html = requests.get(URL, timeout=30).text
    soup = BeautifulSoup(html, "html.parser")
    element = soup.select_one(SELECTOR)
    text = element.get_text(strip=True)
    digits = "".join(c for c in text if c.isdigit() or c == ".")
    return float(digits)

def load_state():
    if not os.path.exists(STATE_FILE):
        return None
    with open(STATE_FILE) as f:
        return json.load(f)

def save_state(price):
    with open(STATE_FILE, "w") as f:
        json.dump({"last_price": price}, f)

def send_message(text):
    requests.post(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        json={"chat_id": CHAT_ID, "text": text},
    )

def main():
    current = get_price()
    previous = load_state()

    if previous is None:
        save_state(current)
        return

    if current < previous["last_price"]:
        save_state(current)
        send_message(f"Price dropped: {previous['last_price']} → {current}\n{URL}")

if __name__ == "__main__":
    main()
```

## The schedule

I add a GitHub Actions workflow file at `.github/workflows/check.yml`:

```yaml
name: Price check
on:
  schedule:
    - cron: "0 9 * * *"
  workflow_dispatch:

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.x"
      - name: Install dependencies
        run: pip install requests beautifulsoup4
      - name: Run checker
        env:
          TARGET_URL: ${{ secrets.TARGET_URL }}
          PRICE_SELECTOR: ${{ secrets.PRICE_SELECTOR }}
          TELEGRAM_BOT_TOKEN: ${{ secrets.TELEGRAM_BOT_TOKEN }}
          TELEGRAM
