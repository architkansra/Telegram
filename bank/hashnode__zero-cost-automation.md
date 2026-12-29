# Zero-cost automation

# Building Zero-Cost Automation That Actually Runs

I stopped paying for automation when I realized I was spending twenty-nine dollars a month to move rows between two Google Sheets. The workflow was simple: watch a form submission, copy the email to a CRM, send a confirmation. I built the same thing for the cost of electricity by self-hosting tools and writing small scripts. It has run without a subscription for years.

Here is the stack I use, what it costs, and how I put it together.

## The zero-cost stack

I run everything on an old laptop running Linux. It sits on a shelf, draws about fifteen watts, and requires no cloud credit card.

- **n8n** (self-hosted via Docker) for visual workflows. Idle memory usage is around 150 MB.
- **Python 3** for custom scraping and logic. A typical script runs in under two seconds.
- **SQLite** for local state. It is a single file, requires no server, and costs nothing.
- **cron** for scheduling. I trigger jobs every fifteen minutes.
- **Telegram Bot API** for notifications. Creating a bot is free and has no per-message charge.
- **GitHub Actions** for cloud-based triggers when my home machine is offline. The free tier covers my personal usage.

I do not use Zapier, Make, or any paid SaaS connector for this setup. If a tool asks for a credit card before I can build a workflow, I look for an open-source alternative.

## A concrete automation: price-change monitor

I built this to watch a public product page and alert me when the price changes. It runs entirely on local hardware.

### Step 1: Write the checker script

I created `check_price.py`:

```python
import requests
from bs4 import BeautifulSoup
import sqlite3
import os

URL = "https://example.com/product"
DB = "state.sqlite"
BOT_TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

def get_price():
    html = requests.get(URL, timeout=10).text
    soup = BeautifulSoup(html, "html.parser")
    element = soup.select_one(".price")
    return element.get_text(strip=True) if element else None

def send_telegram(message):
    api = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(api, data={"chat_id": CHAT_ID, "text": message})

def main():
    conn = sqlite3.connect(DB)
    conn.execute("CREATE TABLE IF NOT EXISTS state (key TEXT PRIMARY KEY, value TEXT)")
    current = get_price()
    row = conn.execute("SELECT value FROM state WHERE key='last_price'").fetchone()
    last = row[0] if row else None

    if current and current != last:
        conn.execute("INSERT OR REPLACE INTO state (key, value) VALUES (?, ?)", ("last_price", current))
        conn.commit()
        send_telegram(f"Price changed: {current}")

    conn.close()

if __name__ == "__main__":
    main()
```

### Step 2: Containerize it

I wrote a `Dockerfile`:

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY check_price.py .
CMD ["python", "check_price.py"]
```

`requirements.txt` contains:

```
requests==2.31.0
beautifulsoup4==4.12.2
```

### Step 3: Schedule with cron

I built the image and added a crontab entry:

```
*/15 * * * * /usr/bin/docker run --
