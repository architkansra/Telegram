# Zero-cost automation

# How I Run Automations for Zero Dollars a Month

I stopped paying for automation tools after I realized most of my workflows never needed more than a few minutes of compute time per day. What I needed was reliability, not enterprise features. I built a personal automation stack that costs exactly nothing, and I have kept it running for years without entering a credit card anywhere.

Here is the system I actually use, with the exact tools, limits, and steps.

## The stack I rely on

I use three tools because together they cover almost every trigger and action I need:

- **GitHub Actions** — 2,000 free minutes per month for private repositories, unlimited for public ones. I use it as the scheduler and compute engine.
- **Google Apps Script** — Completely free. It acts as the glue between Google services and external webhooks.
- **A self-hosted n8n instance** — I run it on an old laptop with Docker. The software is fair-code and free to self-host. The only cost is electricity, which I would spend anyway.

If you do not have spare hardware, you can replace n8n with Make’s free tier (1,000 operations per month) or Zapier’s free tier (100 tasks per month). The logic remains the same.

## One automation I run every week

Every Monday at 09:00, a GitHub Actions workflow checks a public job board RSS feed, filters for entries containing “Python” or “automation,” and appends matches to a Google Sheet. If there are new matches, it sends me a Slack message through an incoming webhook.

Here is the exact sequence.

### Step 1: Create the Google Sheet and Apps Script

1. Open Google Sheets and create a new spreadsheet.
2. Name the columns: `Title`, `Link`, `Published`, `Matched Keyword`.
3. Click **Extensions > Apps Script**.
4. Delete the default code and paste this:

```javascript
function doPost(e) {
  var sheet = SpreadsheetApp.openById("YOUR_SHEET_ID").getSheets()[0];
  var data = JSON.parse(e.postData.contents);
  
  data.items.forEach(function(item) {
    sheet.appendRow([item.title, item.link, item.published, item.keyword]);
  });
  
  return ContentService.createTextOutput("OK");
}
```

5. Replace `YOUR_SHEET_ID` with the ID from your spreadsheet URL.
4. Click **Deploy > New deployment**, select **Web app**, set “Execute as” to *Me*, and “Who has access” to *Anyone*.
5. Copy the deployment URL. This is your webhook endpoint.

### Step 2: Write the GitHub Actions workflow

In a private GitHub repository, create `.github/workjobs/weekly-scan.yml`:

```yaml
name: Weekly Job Scan

on:
  schedule:
    - cron: '0 9 * * 1'
  workflow_dispatch:

jobs:
  scan:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: Install dependencies
        run: pip install feedparser requests

      - name: Run scanner
        env:
          WEBHOOK_URL: ${{ secrets.WEBHOOK_URL }}
          SLACK_WEBHOOK: ${{ secrets.SLACK_WEBHOOK }}
        run: python scripts/scan_feed.py
```

### Step 3: The Python script

Create `scripts/scan_feed.py`:

```python
import feedparser
import requests
import os

RSS_URL = "https://
