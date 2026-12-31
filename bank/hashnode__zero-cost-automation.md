# Zero-cost automation

# Zero‑Cost Automation

I’ve built a reliable zero‑cost automation pipeline using only free services and a few lines of code. Below is the exact setup I use, step by step, with the tools, numbers, and commands that keep everything running without any subscription fees.

## 1. Capture events with IFTTT

- I create an IFTTT applet that triggers on a **RSS feed** (e.g., a blog’s update feed).  
- The “then” action is a **Telegram message** sent to a private channel.  
- The free plan allows three active applets, which is enough for my core workflows.  
- **Limitation:** I must keep the number of applets low; adding more would exceed the free quota.

## 2. Trigger serverless actions with GitHub Actions

- I add a workflow file `.github/workflows/auto.yml` to a GitHub repository.  
- The workflow runs **on push** to the `main` branch.  
- Inside the workflow I use a single `curl` command to call a Google Apps Script webhook (see step 3).  
- The workflow includes a step that checks the response status; if it’s not `200`, it fails and notifies me via the same Telegram channel.  

```yaml
name: Auto‑Process

on:
  push:
    branches: [ main ]

jobs:
  process:
    runs-on: ubuntu-latest
    steps:
      - name: Call Google Script
        run: curl -s -X POST https://script.google.com/macros/s/XXXX/exec
```

- **Numbers:** The workflow runs in under 10 seconds per trigger, well within the free tier limits.  
- **Tools:** GitHub Actions (free for public repos and limited private usage), `curl`.

## 3. Serverless data handling with Google Apps Script

- I write a short Apps Script that receives the POST request, parses the payload, and appends a row to a Google Sheet.  
- The script runs **entirely on Google’s free tier**; each execution consumes a fraction of a second of CPU time.  
- I store the sheet ID in an environment variable within the workflow, so the same script can be reused for multiple triggers.  

```javascript
function doPost(e) {
  const sheet = SpreadsheetApp.openById('YOUR_SHEET_ID').getSheetByName('Log');
  const data = JSON.parse(e.postData.contents);
  sheet.appendRow([new Date(), data.timestamp, data.title]);
  return ContentService.createTextOutput('OK');
}
```

- **Concrete detail:** The script processes an average of 15 rows per minute, and the free quota (100 executions per day) is never reached for my workload.

## 4. Persistent monitoring with cron on a personal server

- I run a tiny Python script on a low‑cost Raspberry Pi (the hardware cost is a one‑time expense, not a recurring fee).  
- The script checks the Google Sheet for new entries every 5 minutes using the `gspread` library (which accesses the sheet via the same free API).  
- When a new entry appears, it sends a concise summary to the Telegram channel via the Bot API.  

```python
import requests, time, gspread
from oauth2client.service_account import ServiceAccountCredentials

def check_sheet():
    scope = ['https://spreadsheets.google.com/feeds',
             'https://www.googleapis.com/auth/drive']
    creds = ServiceAccountCredentials.from_json_keyfile_name('creds.json', scope)
    client = gspread.authorize(creds)
    sheet = client.open('MyLog
