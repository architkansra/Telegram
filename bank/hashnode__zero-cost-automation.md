# Zero-cost automation

# Zero-Cost Automation: Running Scheduled Workflows Without SaaS Fees

I stopped paying for automation after my monthly bill hit $29 for a workflow that ran 40 times. The job was simple: watch an RSS feed, filter for three keywords, and post matches to a Discord channel. I rebuilt the same logic with free tools and have not paid for automation since.

Here is the stack I use and one end-to-end example you can copy.

## The zero-cost stack

- **GitHub Actions**: 2,000 free minutes per month for public repositories. Good for scheduled jobs that run on a cron schedule.
- **Google Apps Script**: Free with a Google account. Gives you time-driven triggers and direct access to Gmail, Drive, Sheets, and Calendar.
- **n8n (self-hosted)**: Free to run on your own hardware. I run it on an old laptop connected to home power, so the only cost is electricity.
- **Cron + Bash**: Built into Linux and macOS. Best for local file moves, database dumps, and log rotation.

I do not use Zapier, Make, or IFTTT for production workflows. Their free tiers cap executions too low, and the paid plans charge per task, which makes unpredictable workloads expensive.

## Concrete example: page-change monitor with GitHub Actions

I use this to track a public changelog page and alert me when it updates.

**Step 1: Create the workflow file.**  
`.github/workflows/monitor.yml`

```yaml
name: Monitor Page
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
          python-version: '3.11'
      - name: Install dependencies
        run: pip install requests beautifulsoup4
      - name: Run monitor script
        run: python monitor.py
        env:
          DISCORD_WEBHOOK: ${{ secrets.DISCORD_WEBHOOK }}
```

**Step 2: The Python script.**  
`monitor.py`

```python
import os
import hashlib
import requests
from bs4 import BeautifulSoup

URL = "https://example.com/changelog"
STATE_FILE = "last_hash.txt"
WEBHOOK = os.getenv("DISCORD_WEBHOOK")

def fetch_hash():
    r = requests.get(URL, timeout=15)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    content = soup.get_text(strip=True)
    return hashlib.sha256(content.encode()).hexdigest()

def load_last_hash():
    if not os.path.exists(STATE_FILE):
        return None
    with open(STATE_FILE, "r") as f:
        return f.read().strip()

def save_hash(h):
    with open(STATE_FILE, "w") as f:
        f.write(h)

def notify(text):
    if not WEBHOOK:
        return
    requests.post(WEBHOOK, json={"content": text}, timeout=10)

current = fetch_hash()
previous = load_last_hash()

if previous is None:
    save_hash(current)
elif current != previous:
    save_hash(current)
    notify(f"Changelog updated: {URL}")
```

**Step 3: Add the secret.**  
In GitHub, go to Settings > Secrets and variables > Actions, and add `DISCORD_WEBHOOK` with your Discord webhook URL.

**The numbers:** This runs four times per day. Each run takes about 15 seconds. That
