# Zero-cost automation

# Building Zero-Cost Automation with GitHub Actions and Free Webhooks

I stopped paying for automation when I realized most of my repetitive tasks could run on free infrastructure I already had access to. The catch is that "free" usually means constrained, not unlimited. I run my automations on a combination of self-hosted scripts and platform free tiers, and I treat every workflow as disposable until it proves it saves me time.

## The stack I use

I rely on four tools that cost nothing to operate within normal personal limits:

- **GitHub Actions**: 2,000 free minutes per month on private repositories, unlimited on public ones. Linux runners with Python pre-installed.
- **Python 3**: Standard library plus `requests` for HTTP calls. No paid APIs required.
- **Discord webhook**: A free URL that accepts POST messages. No developer portal or API key rotation needed.
- **GitHub Gist or repository file**: A lightweight key-value store to remember the last state of whatever I am monitoring.

I avoid platforms that require a credit card to start, even if they offer a trial. If I cannot run it without entering billing details, it is not zero-cost automation to me.

## A concrete automation: page-change monitor

Here is a workflow I run to track changes on a public page without paying for a monitoring service. It checks a target URL every six hours, hashes the HTML, compares it to the previous hash, and sends a Discord message if something changed.

### Step 1: Create the repository

Create a private GitHub repository called `page-monitor`. In the repository settings, go to Secrets and variables > Actions, and add a repository secret named `DISCORD_WEBHOOK_URL` with your Discord webhook URL as the value.

### Step 2: Write the monitor script

Add a file named `monitor.py` to the repository:

```python
import hashlib
import os
import requests

TARGET_URL = os.environ.get("TARGET_URL", "https://example.com")
WEBHOOK_URL = os.environ.get("DISCORD_WEBHOOK_URL")
STATE_FILE = "last_hash.txt"

def fetch_page():
    response = requests.get(TARGET_URL, timeout=30)
    response.raise_for_status()
    return response.text

def get_hash(content):
    return hashlib.sha256(content.encode("utf-8")).hexdigest()

def load_last_hash():
    if not os.path.exists(STATE_FILE):
        return None
    with open(STATE_FILE, "r") as f:
        return f.read().strip()

def save_hash(new_hash):
    with open(STATE_FILE, "w") as f:
        f.write(new_hash)

def send_discord(message):
    payload = {"content": message}
    requests.post(WEBHOOK_URL, json=payload, timeout=10)

def main():
    content = fetch_page()
    current_hash = get_hash(content)
    last_hash = load_last_hash()

    if last_hash is None:
        save_hash(current_hash)
        return

    if current_hash != last_hash:
        send_discord(f"Change detected on {TARGET_URL}")
        save_hash(current_hash)

if __name__ == "__main__":
    main()
```

### Step 3: Add the GitHub Actions workflow

Create `.github/workflows/monitor.yml`:

```yaml
name: Page Monitor

on:
  schedule:
    - cron: '0 */6 * * *'
  workflow_dispatch:

jobs:
  check:
    runs-on: ubuntu-latest
    env:
      TARGET_URL: "https://example.com"
      DISCORD_WEBHOOK_URL: ${{ secrets.DISCORD_WEBHOOK_URL }}
    steps:
      - uses: actions/checkout@v4
      - name: Set up
