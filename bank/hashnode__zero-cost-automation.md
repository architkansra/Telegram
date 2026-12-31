# Zero-cost automation

# Building Zero-Cost Automation Pipelines

I stopped paying for automation tools after my monthly bill hit $89 for workflows that mostly sat idle. The tasks were simple: watch a folder, rename files, send a Slack message, and log a row in a spreadsheet. I rebuilt the same system for zero dollars using free tiers and self-hosted open-source software, and it has run without a paid subscription for years.

Here is the stack I actually use, the exact steps for one working pipeline, and the trade-off you should accept before you start.

## The zero-cost stack

These are the tools I rely on, with their hard free limits so you can plan around them:

- **GitHub Actions**: 2,000 free minutes per month for private repositories. Enough for a few scheduled scripts that run for under a minute each.
- **n8n self-hosted**: Free and open source. I run it on an always-free ARM compute instance (4 OCPU, 24 GB RAM). You must manage updates, backups, and uptime yourself.
- **Make.com**: 1,000 operations per month on the free plan. Good for connecting two or three apps without writing code.
- **Google Apps Script**: Free with a Google account. Triggers, email sending, and Drive manipulation are included, subject to daily quotas.
- **Cloudflare Workers**: 100,000 requests per day on the free tier. Useful for lightweight webhooks and API glue.
- **Telegram Bot API**: Free for sending messages to your own chat. Ideal for alerts when you do not want to pay for SMS or email API credits.

## A concrete pipeline: page-change monitor

I use this to track a pricing page and get notified when the numbers change. It costs nothing and runs on a schedule.

### Step 1: Write the checker script

Create a Python file called `check_page.py`:

```python
import requests
from bs4 import BeautifulSoup
import hashlib
import os

URL = os.environ.get("TARGET_URL")
STATE_FILE = "last_hash.txt"

response = requests.get(URL, timeout=15)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")
# Target only the pricing table so ads do not trigger false positives
content = soup.select_one(".pricing-table").get_text(strip=True)
current_hash = hashlib.sha256(content.encode()).hexdigest()

changed = False
if os.path.exists(STATE_FILE):
    with open(STATE_FILE, "r") as f:
        old_hash = f.read().strip()
    changed = current_hash != old_hash

if changed:
    with open(STATE_FILE, "w") as f:
        f.write(current_hash)
    print("CHANGED")
else:
    print("NO CHANGE")
```

### Step 2: Add a GitHub Actions workflow

Create `.github/workflows/price-check.yml` in your repository:

```yaml
name: Price Check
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
      - name: Run checker
        env:
          TARGET_URL: ${{ secrets.TARGET_URL }}
        run: python check_page.py
```

### Step 3: Add the notification step

If the script prints `CHANGED`, send yourself a Telegram message. Add this job to the same workflow file:

```yaml
      -
