# Zero-cost automation

# Zero-Cost Automation: The Stack I Run for $0

I started automating because I was tired of copying data between spreadsheets and had no budget for software. My first script was a 12-line Python file that renamed 200 image files in a folder. It took me 40 minutes to write and saved me two hours every week. That was the moment I realized automation does not require a credit card; it requires a language runtime and a trigger.

Here is the stack I actually use, the exact workflow I built with it, and the trade-off no one mentions up front.

## The Zero-Cost Stack

These are the tools I keep in regular rotation. None of them require a paid plan for the volume I run.

- **Python 3** — The glue. I write scripts in Python because `pip install` handles almost every integration I need.
- **GitHub Actions** — Free CI minutes. I use it to run scripts on a schedule without leaving a computer turned on.
- **n8n (self-hosted)** — A visual workflow tool I run inside Docker on an old laptop. The community edition is free under a fair-code license.
- **Google Apps Script** — Free JavaScript environment tied to a Google account. Good for touching Google Sheets, Gmail, and Calendar without provisioning a server.
- **Telegram Bot API** — Free messaging endpoint. I use it to receive alerts from scripts instead of paying for SMS or push notification services.
- **SQLite** — A file-based database that requires no server installation. It lives as a single file on disk.

Total recurring cost: zero dollars.

## A Concrete Workflow: Daily Digest

I built a daily digest that scans a public RSS feed, filters entries for specific keywords, and sends a summary to my phone. Here is the exact setup.

**Step 1: Create a Telegram bot.**  
Message the BotFather on Telegram, create a new bot, and save the API token. Note the chat ID by sending the bot a message and calling `https://api.telegram.org/bot<TOKEN>/getUpdates`.

**Step 2: Write the Python script.**  
Save this as `digest.py`:

```python
import feedparser
import requests
import os

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]
FEED_URL = "https://example.com/rss"

feed = feedparser.parse(FEED_URL)
keywords = ["automation", "python", "productivity"]
matches = []

for entry in feed.entries:
    text = (entry.title + " " + entry.get("summary", "")).lower()
    if any(k in text for k in keywords):
        matches.append(f"{entry.title}\n{entry.link}")

if matches:
    message = "New items:\n\n" + "\n\n".join(matches[:5])
else:
    message = "No matches today."

url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
requests.post(url, data={"chat_id": CHAT_ID, "text": message})
```

**Step 3: Add a GitHub Actions workflow.**  
Create `.github/workflows/digest.yml`:

```yaml
name: Daily Digest
on:
  schedule:
    - cron: '0 8 * * *'
  workflow_dispatch:

jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: pip install feedparser requests
      - name: Run digest
        env:
          BOT_TOKEN: ${{ secrets.BOT_TOKEN }}
