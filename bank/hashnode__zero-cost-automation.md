# Zero-cost automation

# Building a Zero-Cost Automation Stack

I stopped paying for automation tools after I realized I was paying $19 a month to run a Python script for forty-five seconds once a day. The math never made sense, so I rebuilt my personal automation pipeline using only free tiers, self-hosted software, and scripts I maintain myself. It has been running without a paid subscription for over two years. Here is how it works, and where it falls short.

## The rule I follow

I only automate something after I have done it manually at least once a week for a month. If a task is not repetitive enough to bore me, it is not worth the maintenance cost of an automation. This keeps my stack small enough to run entirely on free resources.

## The zero-cost stack

These are the specific tools I use, with their actual free limits:

- **GitHub Actions**: 2,000 free minutes per month for private repositories, unlimited for public ones. I use it as the scheduler.
- **Python 3**: Runs inside the GitHub Actions runner. No server to manage.
- **Telegram Bot API**: Completely free. I use it for notifications instead of paid SMS or email API services.
- **Google Apps Script**: Free, browser-based JavaScript environment that reads and writes to Google Sheets. I use it as a lightweight database.
- **BeautifulSoup and requests**: Standard Python libraries for scraping and HTTP calls. Pre-installed on GitHub runners.

Total monthly cost: zero dollars.

## A concrete example: price-drop watcher

I wanted to know when a specific computer part dropped below a target price. I did not want to check the product page every morning. Here is the exact workflow I built.

### Step 1: Create the notification channel

I opened Telegram, searched for @BotFather, and created a new bot. BotFather gave me an API token. I then messaged my new bot once so it knew my chat ID. I copied both values: the token looks like `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`, and the chat ID is a simple number like `987654321`.

### Step 2: Write the checker script

I created a file called `check_price.py` in a private GitHub repository:

```python
import os
import requests
from bs4 import BeautifulSoup

URL = "https://example-store.com/product/12345"
TARGET_PRICE = 189.00

headers = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64)"}
response = requests.get(URL, headers=headers, timeout=15)
soup = BeautifulSoup(response.text, "html.parser")

price_element = soup.select_one(".price-current")
if not price_element:
    raise SystemExit("Could not find price element")

price_text = price_element.get_text(strip=True).replace("$", "").replace(",", "")
current_price = float(price_text)

if current_price <= TARGET_PRICE:
    token = os.environ["TELEGRAM_TOKEN"]
    chat_id = os.environ["TELEGRAM_CHAT_ID"]
    message = f"Price drop alert: ${current_price} (target: ${TARGET_PRICE})\n{URL}"
    requests.post(
        f"https://api.telegram.org/bot{token}/sendMessage",
        data={"chat_id": chat_id, "text": message},
        timeout=10,
    )
```

The script fetches the page, parses the price, and if it is at or below my target, it sends a Telegram message.

### Step 3: Schedule it with GitHub Actions

I added `.github/workflows/price-check.yml`:

```yaml
name: Price
