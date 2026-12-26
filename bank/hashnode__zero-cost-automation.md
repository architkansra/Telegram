# Zero-cost automation

# Zero-Cost Automation: My Free-Tier Stack for Hands-Off Workflows

I stopped paying for automation when a platform asked me $29 per month to run a workflow that took ninety seconds and executed twice a day. At that price, the tool cost more than the value it saved. I rebuilt the same logic using only free tiers, open-source software, and hardware I already owned, and it has run without a subscription ever since.

Here is the stack I use, a concrete example of how I put it together, and the one trade-off you should accept before you start.

## The zero-cost stack

I combine four categories of tools. None of them require a credit card to get started.

| Layer | Tool | Free limit I work within |
|-------|------|--------------------------|
| Scheduling and orchestration | GitHub Actions | 2,000 build minutes per month |
| Self-hosted workflow engine | n8n | Runs on my own hardware; no seat licenses |
| Scripting language | Python 3 | Pre-installed on most Linux systems |
| Lightweight database | SQLite | Single file; no server to manage |
| Notifications | Telegram Bot API | Unlimited messages for personal bots |
| Hosting | Oracle Cloud Always Free | 1 ARM instance with up to 24 GB RAM and 4 OCPUs |

If you do not have a spare server, you can run n8n on a Raspberry Pi or an old laptop. If you do not want to manage a server at all, GitHub Actions can trigger scripts on a cron schedule without any infrastructure on your end.

## Walkthrough: A price-change monitor that costs nothing

I use this exact pattern to watch product pages and restock alerts. It checks a target page once per hour, compares the current price to the last known price, and sends me a Telegram message when it changes.

### Step 1: Write the check script

I keep a single Python file called `check_price.py`. It uses `requests` to fetch the page and `BeautifulSoup` to extract the price element.

```python
import requests
from bs4 import BeautifulSoup
import sqlite3
import os

URL = "https://example-shop.com/product/12345"
SELECTOR = ".price-current"
DB_FILE = "state.db"
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def get_current_price():
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(URL, headers=headers, timeout=15)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    element = soup.select_one(SELECTOR)
    return element.get_text(strip=True) if element else None

def get_stored_price():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS prices (id INTEGER PRIMARY KEY, value TEXT)")
    cursor.execute("SELECT value FROM prices WHERE id = 1")
    row = cursor.fetchone()
    conn.close()
    return row[0] if row else None

def save_price(price):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("INSERT OR REPLACE INTO prices (id, value) VALUES (1, ?)", (price,))
    conn.commit()
    conn.close()

def send_telegram(message):
    if not TELEGRAM_TOKEN or not TELEGRAM_CHAT_ID:
        print("Telegram credentials missing")
        return
    api_url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": TELEGRAM_CHAT_ID, "
