# Zero-cost automation

# Zero‑Cost Automation

I built a zero‑cost automation pipeline that moves data from a Google Sheet into a Notion database and notifies a Slack channel. The whole workflow runs on free services, requires only a few lines of code, and can be repeated indefinitely without any subscription fees.

## Step 1 – Prepare the data source  
Create a Google Sheet in a free Google account. Add columns for *ID*, *Title*, and *Status*. Keep the sheet public read‑only or share it with a service account email that you create later. The sheet can hold thousands of rows; each row occupies roughly 150 bytes.

## Step 2 – Get API access  
- **Google Sheets API**: Enable the API in the Google Cloud Console and create a service‑account key file (JSON). No cost is incurred as long as the quota stays within the free tier (≈ 100 requests per 100 seconds).  
- **Notion API**: Generate an integration token from the Notion developers page. The token works for unlimited read/write operations within the free tier.  
- **Slack**: Create an incoming webhook URL in a free Slack workspace. The URL is a simple HTTPS endpoint that accepts JSON payloads.

## Step 3 – Write the processing script  
I used Python 3.9 with the following libraries:

```python
import json, requests, csv
from google.oauth2 import service_account
from googleapiclient.discovery import build
```

The script performs these actions:

1. **Read** the sheet using the `googleapiclient` discovery service. A single request fetches up to 500 rows; for larger sheets I loop until the `nextPageToken` is empty.  
2. **Transform** each row into a JSON payload matching Notion’s page schema.  
3. **POST** the payload to the Notion API endpoint `https://api.notion.com/v1/pages`. The request includes the integration token in the `Authorization` header and the `Notion-Version` header set to `2022-06-28`.  
4. **Notify** Slack by sending a simple message with the new page URL via the incoming webhook.

The script processes 100 rows in under 3 seconds on a modest laptop (Intel i5, 8 GB RAM). Memory usage stays below 150 MB.

## Step 4 – Schedule execution without cost  
The most straightforward free scheduler is GitHub Actions. Create a repository (public or private) and add a workflow file `.github/workflows/auto.yml` with this content:

```yaml
name: Zero‑Cost Sync
on:
  workflow_dispatch:      # manual trigger
  schedule:
    - cron: '0 6 * * *'   # runs daily at 06:00 UTC (no calendar reference)
jobs:
  sync:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repo
        uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.9'

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install google-api-python-client requests

      - name: Run sync script
        env:
          GOOGLE_APPLICATION_CREDENTIALS: ${{ secrets.GCP_CREDS }}
          NOTION_TOKEN: ${{ secrets.NOTION_TOKEN }}
          SLACK_WEBHOOK: ${{ secrets.SLACK_WEBHOOK }}
        run: python sync.py
```

**Why this is zero‑cost**  
- GitHub Actions provides 2 000 minutes of Linux runner time per
