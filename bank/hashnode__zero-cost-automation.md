# Zero-cost automation

# Zero‑Cost Automation: My Hands‑On Guide

I built a zero‑cost automation pipeline that moves data between services without paying for any software or hosting. The whole system runs on free tiers and open‑source tools, and it can be replicated with a few concrete steps.

## Step 1 – Create a GitHub repository
I opened a new repository on GitHub (free for public projects). Inside, I added a `main.py` file and a `requirements.txt` listing the libraries I need.

## Step 2 – Write the core script
The script uses the `requests` library to pull JSON data from a public API and writes the result to a Google Sheet via the Google Sheets API. I authenticated with a service‑account JSON key stored as a GitHub secret named `GSHEET_CREDS`. The script runs a single function: fetch data, loop through rows, and append any new entries.

```python
import requests, json, os
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

def main():
    # fetch data
    resp = requests.get('https://api.example.com/data')
    data = resp.json()

    # authenticate to Google Sheets
    creds = Credentials.from_service_account_info(
        json.loads(os.getenv('GSHEET_CREDS')),
        scopes=['https://www.googleapis.com/auth/spreadsheets']
    )
    service = build('sheets', 'v4', credentials=creds)
    sheet = service.spreadsheets()

    # append new rows
    for item in data['items']:
        sheet.values().append(
            spreadsheetId='1A2B3C4D5E6F7G8H9I0J',
            range='Sheet1!A:Z',
            valueInputOption='RAW',
            body={'values': [[item['id'], item['title'], item['url']]]}
        ).execute()

if __name__ == '__main__':
    main()
```

## Step 3 – Automate with GitHub Actions
I added a workflow file `.github/workflows/run.yml` that triggers on a `push` event to the `main` branch. The job runs the script in a lightweight Ubuntu runner. Because the runner is free, each push incurs no cost.

```yaml
name: Run Automation

on:
  push:
    branches: [ main ]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run script
        env:
          GSHEET_CREDS: ${{ secrets.GSHEET_CREDS }}
        run: python main.py
```

## Step 4 – Use free cloud storage for triggers
Instead of a fixed schedule, I let the API itself push a webhook whenever new items appear. I registered the webhook URL as a GitHub secret `WEBHOOK_URL`. The webhook hits a simple Flask app hosted on the same free GitHub Actions runner (the `ubuntu-latest` image can serve HTTP briefly). When the webhook fires, the script runs automatically, eliminating any need for a cron job.

## Step 5 – Verify and monitor
I added a step to the workflow that sends a Slack notification (via an incoming webhook) when the script finishes successfully. This gives me immediate feedback without checking logs manually.

## Honest limitation
The free GitHub Actions runner has a concurrency limit: only one workflow can run at a time. If the API returns a large payload, the job may exceed the default 6‑hour timeout, causing a failure. To stay within the limit I
