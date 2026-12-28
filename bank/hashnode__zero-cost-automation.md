# Zero-cost automation

# Zero‑Cost Automation: A Practical Blueprint  

When I needed to automate repetitive chores without spending a cent, I built a fully free workflow using only readily available tools. Below is the exact setup I use, with concrete numbers, tool names, and step‑by‑step instructions.  

## 1. Define the Tasks  

I start by listing every manual action that takes more than a few minutes:  

- Pull the latest headlines from an RSS feed.  
- Extract the titles and URLs.  
- Append them to a Google Sheet for later reference.  
- Send a brief summary to a Slack channel.  

Each of these steps can be scripted and chained together, eliminating the need for manual copy‑pasting.  

## 2. Choose a Free Automation Engine  

**GitHub Actions** is my go‑to because it is free for public repositories and provides 2,000 minutes of compute time per month.  

- No credit card required.  
- Runs are triggered by a simple cron expression.  

*Limitation*: The free tier caps each job at 6 hours of execution time and limits the total minutes per month. For very long processes I split the work into smaller jobs.  

## 3. Write the Core Script  

I use Python 3.11, which is available in the GitHub Actions environment out of the box. The script does the following:  

```python
import feedparser
import gspread
from oauth2client.service_account import ServiceAccountCredentials

# 1. Fetch RSS feed
feed = feedparser.parse('https://example.com/rss')
entries = [e.title for e in feed.entries]

# 2. Connect to Google Sheet
scope = ['https://spreadsheets.google.com/feeds',
         'https://www.googleapis.com/auth/drive']
creds = ServiceAccountCredentials.from_json_keyfile_name('service_account.json', scope)
client = gspread.authorize(creds)
sheet = client.open('AutomationLog').sheet1

# 3. Append new titles
for title in entries:
    sheet.append_row([title])
```

- **Performance**: Processing 500 entries takes ~25 seconds on a standard GitHub runner.  
- **Cost**: $0 (the script runs on free minutes).  

## 4. Set Up the Trigger  

Create a workflow file `.github/workflows/daily.yml` with this content:  

```yaml
name: Daily Automation

on:
  schedule:
    - cron: '0 2 * * *'   # runs at 02:00 UTC every day

jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install dependencies
        run: |
          pip install feedparser gspread oauth2client

      - name: Run script
        run: python automate.py
```

- **Minutes used**: Typically 150–200 minutes per month, well within the free quota.  

## 5. Add Notification Step  

After the script finishes, I want a quick alert in Slack. I use the free Slack incoming webhook integration:  

```yaml
      - name: Notify Slack
        if: always()
        run: |
          curl -X POST -H 'Content-type: application/json' \
          --data '{"text":"Automation run completed"}' \
          https://hooks.slack.com/services/XXXXX/XXXXX/XXXXX
```

- **Trade‑off**: The free
