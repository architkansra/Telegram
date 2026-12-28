# Zero-cost automation

# How I Run Automations for Zero Dollars

I stopped paying for automation when I realized my monthly subscription was doing something a 20-line Python script could handle. The task was simple: check a webpage for changes and send me a message when something new appeared. I was paying $19 a month for a workflow that ran once a day and took less than ten seconds to execute. That did not make sense.

Here is the exact setup I use to run scheduled automations without spending money, including the specific tools, file contents, and numbers I track.

## The zero-cost stack

I use four components. All of them have permanent free tiers or are completely open source.

1. **GitHub Actions** — 2,000 free minutes per month for private repositories, unlimited for public repositories. This is my scheduler and runner.
2. **Python 3** — Standard library plus `requests` and `beautifulsoup4`. I write the logic locally, then push it to the repository.
3. **Telegram Bot API** — Free, no credit card required. I use it as the notification channel because it delivers messages instantly and has a generous rate limit.
4. **GitHub Secrets** — Encrypted environment variables stored in the repository settings. I never hardcode API tokens in the script.

## A concrete automation: page-change monitor

This is the workflow I run every morning at 08:00 UTC. It fetches a target URL, extracts the page title and the first heading, compares them to the last known values, and sends me a Telegram message if anything changed.

### Step 1: Create the bot

Open Telegram, search for `@BotFather`, and send `/newbot`. Follow the prompts to name your bot. BotFather replies with an API token that looks like `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`.

### Step 2: Get your chat ID

Send a message to your new bot. Then open this URL in a browser, replacing `YOUR_TOKEN` with the token from BotFather:

```
https://api.telegram.org/botYOUR_TOKEN/getUpdates
```

Look for `"chat":{"id":123456789}`. That number is your chat ID.

### Step 3: Write the Python script

Save this as `monitor.py` in your project folder:

```python
import os
import requests
from bs4 import BeautifulSoup

URL = os.environ.get("TARGET_URL")
BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")
STATE_FILE = "state.txt"

def fetch_page():
    headers = {"User-Agent": "Mozilla/5.0 (compatible; monitor-bot/1.0)"}
    response = requests.get(URL, headers=headers, timeout=15)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    title = soup.title.string.strip() if soup.title else ""
    heading = soup.find("h1")
    heading_text = heading.get_text(strip=True) if heading else ""
    return f"{title} || {heading_text}"

def load_previous():
    if not os.path.exists(STATE_FILE):
        return ""
    with open(STATE_FILE, "r", encoding="utf-8") as f:
        return f.read().strip()

def save_current(content):
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        f.write(content)

def send_telegram(message):
    api_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message
