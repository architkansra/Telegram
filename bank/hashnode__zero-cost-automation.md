# Zero-cost automation

# Zero-Cost Automation for Online Earnings

I run a small affiliate monitoring system that checks partner pages for new promo codes and posts them to a Telegram channel. The whole stack costs exactly zero dollars per month. I built it using free-tier services and open-source tools, and it has been running without a credit card on file.

Here is the exact setup I use.

## The stack

- **GitHub Actions**: runs the automation on a schedule.
- **Python**: handles the HTTP requests and page parsing.
- **Telegram Bot API**: delivers the alerts.
- **GitHub Secrets**: stores API tokens securely.

I chose these because none of them require a paid plan for this volume of work, and none of them are likely to disappear overnight.

## The workflow

My automation checks a specific deals page once every six hours. If it finds a promo code that has not been posted before, it sends a message to a private Telegram channel where subscribers can use it.

Here are the steps I followed.

### Step 1: Create the Telegram bot

I opened a chat with BotFather in Telegram and created a new bot. BotFather gave me an API token. I also created a private channel, added the bot as an administrator, and noted the channel ID. You need both the token and the channel ID to send messages programmatically.

### Step 2: Set up the GitHub repository

I created a private repository on GitHub. In the repository settings, under Secrets and variables, I added two repository secrets:

- `BOT_TOKEN`: the Telegram bot token.
- `CHAT_ID`: the destination channel ID.

Storing them as secrets keeps them out of the source code.

### Step 3: Write the Python script

I added a file called `check_deals.py` to the repository. The script does three things:

1. Sends an HTTP GET request to the partner deals page with a standard browser user-agent header.
2. Parses the HTML for a specific pattern that indicates a new promo code.
3. Compares the found code against a small local state file to avoid duplicate posts. If the code is new, it calls the Telegram `sendMessage` endpoint and updates the state file.

A simplified version of the request logic looks like this:

```python
import requests

url = "https://partner-example.com/deals"
headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers=headers, timeout=15)
response.raise_for_status()
```

The Telegram message is sent with a POST request to:

```
https://api.telegram.org/bot{BOT_TOKEN}/sendMessage
```

with a JSON body containing `chat_id` and `text`.

### Step 4: Schedule it with GitHub Actions

I added a workflow file at `.github/workflows/deals.yml`:

```yaml
name: Check Deals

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
        run: pip install requests
      - name: Run check
        env:
          BOT_TOKEN: ${{ secrets.BOT_TOKEN }}
          CHAT_ID: ${{ secrets.CHAT_ID }}
        run: python check_deals.py
```

The cron expression `0 */6 * * *` means the action runs at the start of every sixth hour. I can also trigger it manually with the `workflow_dispatch` event if I want to force a check outside the schedule.

### Step 5: Commit and enable Actions

After pushing the code, I went to the Actions tab in GitHub and enabled
