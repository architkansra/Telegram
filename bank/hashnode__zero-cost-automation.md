# Zero-cost automation

# Zero-Cost Automation: My Free-Tier Stack

I used to pay a monthly subscription for a workflow tool that sent me price alerts and logged them to a spreadsheet. After a few billing cycles I realized I was paying for something a shell script could handle. I rebuilt the same system using only free tools and removed the subscription entirely. Here is the exact stack I use, the limits I hit, and how to set it up.

## The zero-cost stack

I rely on four tools that do not require a credit card to start:

- **n8n** (self-hosted): visual workflow builder. I run it in a Docker container on an old laptop that stays plugged in at my desk.
- **GitHub Actions**: time-based triggers that run scripts on GitHub's servers at no cost for public repositories.
- **Google Apps Script**: free JavaScript environment tied to a Google account. Good for reading and writing Sheets, sending email, and interacting with Drive.
- **Telegram Bot API**: completely free message delivery. I use it for alerts instead of paying for SMS or push notification services.

Together these cover scheduling, logic, data storage, and delivery without a monthly fee.

## A concrete example: price monitor

The workflow I run most often checks a product page once per hour. If the price drops below a threshold, it sends me a Telegram message and appends a row to a Google Sheet.

Here are the steps I followed.

### Step 1: Create the bot
I messaged @BotFather in Telegram, created a new bot, and saved the API token. I then started a chat with my bot and used `https://api.telegram.org/bot<TOKEN>/getUpdates` to find my chat ID. I store both values as secrets, never in plain text inside the script.

### Step 2: Write the checker script
I wrote a small Python script that uses `requests` and `BeautifulSoup` to fetch a product page, extract the price text, and compare it to my target number.

```python
import requests
from bs4 import BeautifulSoup
import os

URL = os.environ["PRODUCT_URL"]
TARGET = float(os.environ["TARGET_PRICE"])
TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(URL, headers=headers, timeout=15)
soup = BeautifulSoup(response.text, "html.parser")

price_text = soup.select_one(".price").get_text(strip=True)
current_price = float(price_text.replace("$", "").replace(",", ""))

if current_price <= TARGET:
    message = f"Price drop: ${current_price} (target ${TARGET})\n{URL}"
    telegram_url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(telegram_url, data={"chat_id": CHAT_ID, "text": message})
```

### Step 3: Host it for free
I created a private GitHub repository, added the script, and included a `requirements.txt` file:

```
requests==2.31.0
beautifulsoup4==4.12.2
```

Then I added a GitHub Actions workflow at `.github/workflows/check.yml`:

```yaml
name: Price Check
on:
  schedule:
    - cron: "0 * * * *"
  workflow_dispatch:

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - name: Install dependencies
        run: pip install -r requirements.txt
