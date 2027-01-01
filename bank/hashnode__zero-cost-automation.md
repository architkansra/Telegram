# Zero-cost automation

# Zero-Cost Automation: How I Monitor Web Pages for Changes Without Spending Money

I run a script that checks a specific product page every six hours and sends me a Telegram message when the price changes. It has been running for months, and I have not paid a cent for it. The stack is Python, GitHub Actions, and the Telegram Bot API.

Here is the exact setup I use.

## The tools

- Python 3 with `requests` and `beautifulsoup4`
- A GitHub repository (private or public)
- GitHub Actions free minutes (2,000 minutes per month for private repositories, unlimited for public)
- A Telegram bot created through @BotFather (free)
- A chat ID to receive messages

None of these require a credit card.

## The script

I save this as `monitor.py` in the repository root:

```python
import os
import hashlib
import requests
from bs4 import BeautifulSoup

URL = os.environ.get("TARGET_URL")
SELECTOR = os.environ.get("CSS_SELECTOR")
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")
STATE_FILE = "last_state.txt"

def fetch_current_state():
    response = requests.get(URL, timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    element = soup.select_one(SELECTOR)
    if element is None:
        raise ValueError(f"Selector {SELECTOR} not found on page")
    return element.get_text(strip=True)

def load_last_state():
    if not os.path.exists(STATE_FILE):
        return None
    with open(STATE_FILE, "r", encoding="utf-8") as f:
        return f.read()

def save_state(content):
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        f.write(content)

def send_telegram(message):
    api_url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "HTML"
    }
    requests.post(api_url, json=payload, timeout=30)

def main():
    current = fetch_current_state()
    last = load_last_state()

    if last is None:
        save_state(current)
        return

    if current != last:
        save_state(current)
        message = f"<b>Change detected</b>\n{URL}\n\nNew value: {current}"
        send_telegram(message)

if __name__ == "__main__":
    main()
```

The script pulls the page, extracts the text matched by a CSS selector, compares it to the last saved value, and messages me only when something actually changes. On the first run, it establishes a baseline and stays silent.

## The GitHub Actions workflow

I create `.github/workflows/monitor.yml`:

```yaml
name: Page Monitor

on:
  schedule:
    - cron: '0 */6 * * *'
  workflow_dispatch:

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.x'

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install requests beautifulsoup4

      - name: Run monitor
        env:
          TARGET_URL: ${{ secrets.TARGET_URL }}
          CSS_SELECTOR: ${{ secrets.CSS_SELECTOR }}
          TELEGRAM_TOKEN: ${{ secrets.TELEGRAM_TOKEN }}
          TELEGRAM_CH
