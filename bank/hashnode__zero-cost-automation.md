# Zero-cost automation

# Zero-Cost Automation: Running an Online Earning System on Free Tools

I built my first automated income pipeline with exactly zero dollars in software costs. The only resource I spent was time, and the constraint forced me to learn how each piece actually works instead of relying on a polished dashboard.

Here is the stack I use, the specific workflow I run, and the trade-off you should accept before starting.

## The Free Stack

I combine four tools that all have permanent free tiers:

- **GitHub Actions**: 2,000 free minutes per month for public repositories. This is my scheduler and compute engine.
- **Python 3**: Runs inside the Actions runner. I use `requests` for HTTP calls and `beautifulsoup4` for parsing HTML.
- **Telegram Bot API**: Completely free. I use it as a notification channel because it delivers messages instantly and requires no email backend.
- **Google Sheets**: Acts as a lightweight database and log. I append rows via the Sheets API so I have a history of what the automation found.

None of these require a credit card to start, and none of them expire after a trial period.

## The Workflow: A Price-Drop Monitor

I run a script that checks a product page every six hours and messages me on Telegram when the price falls below a threshold I set. This is useful for sourcing inventory, grabbing affiliate deals, or monitoring service costs.

### Step 1: Create the Telegram bot

Message BotFather on Telegram, create a new bot, and save the API token. Then message your bot once so it knows your chat ID. You can retrieve the chat ID by calling `https://api.telegram.org/bot<TOKEN>/getUpdates` in a browser and looking for the `"chat":{"id":...}` field.

### Step 2: Set up the repository

Create a private GitHub repository. Add a file named `monitor.py`:

```python
import os
import requests
from bs4 import BeautifulSoup

URL = os.environ["TARGET_URL"]
THRESHOLD = float(os.environ["PRICE_THRESHOLD"])
BOT_TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

def check_price():
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(URL, headers=headers, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    # Adjust the selector to match the site you are monitoring
    price_element = soup.select_one(".price")
    if not price_element:
        send_telegram("Could not find price selector.")
        return

    price_text = price_element.get_text(strip=True).replace("$", "").replace(",", "")
    price = float(price_text)

    if price <= THRESHOLD:
        message = f"Price alert: ${price} (target: ${THRESHOLD})\n{URL}"
        send_telegram(message)
    else:
        print(f"Current price ${price} is above threshold.")

def send_telegram(text):
    api_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": text}
    requests.post(api_url, json=payload, timeout=30)

if __name__ == "__main__":
    check_price()
```

### Step 3: Configure the schedule

Create `.github/workflows/monitor.yml`:

```yaml
name: Price Monitor
on:
  schedule:
    - cron: '0 */6 * * *'
  workflow_dispatch:

jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses
