# Zero-cost automation

# Zero-Cost Automation: How I Run Online Tasks Without Paying for Software

I built my first automation because I was tired of checking the same three websites every morning for updates. It cost me nothing to set up, and it still runs without me touching it.

Here is the stack I use, the exact workflow I follow, and the one trade-off I accept.

## The stack I actually use

I do not pay for SaaS subscriptions. Every tool in this list has a free tier that is sufficient for personal automation, or it is completely open source.

- **Python 3** for writing the logic. It is pre-installed on most Linux systems and takes minutes to set up on Windows or macOS.
- **GitHub Actions** for scheduling. A public repository gets 2,000 free minutes of compute time per month, which is more than enough for a task that runs once or twice a day.
- **Telegram Bot API** for notifications. Creating a bot through BotFather is free, and sending messages to yourself costs nothing.
- **SQLite** for local data storage. It requires no server and stores everything in a single file.
- **Google Apps Script** as a free spreadsheet backend when I need to log results somewhere I can open in a browser.

## A concrete example: the change monitor

I run a script that checks a public page for changes, compares the current HTML hash against the last known hash, and sends me a Telegram message only when something actually changed.

The script looks like this:

```python
import hashlib
import os
import requests
import sqlite3

URL = "https://example.com/page-to-watch"
DB = "state.db"
BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

def get_hash():
    response = requests.get(URL, timeout=30)
    return hashlib.sha256(response.content).hexdigest()

def main():
    conn = sqlite3.connect(DB)
    conn.execute("CREATE TABLE IF NOT EXISTS state (key TEXT PRIMARY KEY, value TEXT)")
    row = conn.execute("SELECT value FROM state WHERE key='last_hash'").fetchone()
    old_hash = row[0] if row else None

    new_hash = get_hash()

    if new_hash != old_hash:
        message = f"Change detected on {URL}"
        requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
            data={"chat_id": CHAT_ID, "text": message},
            timeout=30,
        )
        conn.execute(
            "INSERT OR REPLACE INTO state (key, value) VALUES ('last_hash', ?)",
            (new_hash,),
        )

    conn.commit()
    conn.close()

if __name__ == "__main__":
    main()
```

## How I deploy it for zero cost

Step 1: Create a private or public GitHub repository and add the script above as `monitor.py`.

Step 2: Add `requirements.txt` with a single line: `requests`.

Step 3: Store `BOT_TOKEN` and `CHAT_ID` as GitHub repository secrets. Never commit them to the code.

Step 4: Add a workflow file at `.github/workflows/monitor.yml`:

```yaml
name: Monitor
on:
  schedule:
    - cron: '0 8,20 * * *'
  workflow_dispatch:

jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.x'
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run monitor
        env:
          B
