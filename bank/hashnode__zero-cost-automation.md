# Zero-cost automation

# Zero-Cost Automation: My $0 Stack for Repetitive Tasks

I used to pay $29 a month for a workflow tool that connected two apps. After the third price increase, I rebuilt the same automation for zero dollars. It took one weekend and has run unattended ever since.

Here is the exact stack I use, what it costs, and how to put it together.

## The tools I actually run

I combine four free services. None require a credit card to start.

| Tool | What it does for me | Free limit |
|------|---------------------|------------|
| GitHub Actions | Runs scripts on a schedule | 2,000 build minutes per month |
| Python 3 | Parses data and sends requests | Local runtime, no cost |
| Telegram Bot API | Delivers alerts to my phone | Unlimited messages for personal bots |
| feedparser | Reads RSS and Atom feeds | Open-source library |

This setup replaces a paid "if this then that" service. I pay nothing, and I own the logic.

## Example: A daily digest of twelve feeds

I built a bot that checks twelve RSS feeds every six hours, filters for specific keywords, and sends matches to a private Telegram channel. Here is how to reproduce it.

### Step 1: Create the bot
Open Telegram, search for BotFather, and send `/newbot`. Pick a name and username. BotFather returns an API token. Save it somewhere safe; you will paste it into a script later.

### Step 2: Write the Python script
Create a file named `digest.py`. It reads a list of feed URLs, looks for keywords, and posts matches to Telegram.

```python
import feedparser
import requests
import os

FEEDS = [
    "https://example.com/feed.xml",
    "https://anothersite.com/rss",
]

KEYWORDS = ["automation", "python", "productivity"]
BOT_TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

def main():
    seen = load_seen()
    for url in FEEDS:
        feed = feedparser.parse(url)
        for entry in feed.entries[:10]:
            text = (entry.title + " " + getattr(entry, "summary", "")).lower()
            if any(k in text for k in KEYWORDS) and entry.link not in seen:
                message = f"*{entry.title}*\n{entry.link}"
                requests.post(
                    f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
                    json={"chat_id": CHAT_ID, "text": message, "parse_mode": "Markdown"},
                )
                seen.add(entry.link)
    save_seen(seen)

if __name__ == "__main__":
    main()
```

The script stores links it has already sent in a small JSON file so it does not repeat old items.

### Step 3: Store secrets in GitHub
Push the script to a private GitHub repository. Go to Settings > Secrets and variables > Actions. Add two repository secrets:

- `TELEGRAM_TOKEN` — the token from BotFather
- `TELEGRAM_CHAT_ID` — your chat ID, which you can get by messaging the bot `@userinfobot`

### Step 4: Schedule it with GitHub Actions
Create `.github/workflows/digest.yml`:

```yaml
name: Daily Digest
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
        uses: actions/setup-python@v5
        with:
          python-version: '3.11
