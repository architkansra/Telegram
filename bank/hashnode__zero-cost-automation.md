# Zero-cost automation

# Zero‑Cost Automation for the Long‑Term

I built a zero‑cost automation pipeline that runs continuously without any subscription fees. The system uses only free tiers and open‑source tools, so it can be set up once and left to operate indefinitely.

## Overview of the Stack
- **Trigger**: GitHub Actions scheduled workflow (free for public repositories) fires every 6 hours.
- **Processing**: A lightweight Python script (≈30 lines) runs inside the GitHub Action, reads a JSON payload from a webhook, and writes results to a Google Sheet via Apps Script.
- **Storage**: Google Sheets (free with a personal Google account) holds the data log.
- **Notification**: IFTTT webhook posts a concise summary to a Discord channel (free tier allows up to 5 applets).

## Step‑by‑Step Implementation

1. **Create a GitHub repository** (public or private; the free tier covers both).  
   Add a file named `.github/workflows/auto.yml` with the following content:

   ```yaml
   name: Auto Run
   on:
     schedule:
       - cron: '0 */6 * * *'
   jobs:
     run:
       runs-on: ubuntu-latest
       steps:
         - name: Checkout code
           uses: actions/checkout@v3

         - name: Set up Python
           uses: actions/setup-python@v4
           with:
             python-version: '3.11'

         - name: Install dependencies
           run: |
             python -m pip install --upgrade pip
             pip install requests

         - name: Run automation script
           env:
             WEBHOOK_URL: ${{ secrets.WEBHOOK_URL }}
             DISCORD_WEBHOOK: ${{ secrets.DISCORD_WEBHOOK }}
           run: python automate.py
   ```

   The `cron` expression `0 */6 * * *` means the job runs every six hours, a rate that stays within the free quota.

2. **Write the Python script** (`automate.py`). Example:

   ```python
   import requests, json, os

   def fetch_data():
       resp = requests.get(os.getenv('WEBHOOK_URL'))
       resp.raise_for_status()
       return resp.json()

   def log_to_sheet(data):
       sheet_url = 'https://script.google.com/macros/s/XXXX/exec'  # Apps Script endpoint
       payload = {'value': json.dumps(data)}
       requests.post(sheet_url, json=payload)

   def post_to_discord(summary):
       webhook = os.getenv('DISCORD_WEBHOOK')
       requests.post(webhook, json={'content': summary})

   if __name__ == '__main__':
       data = fetch_data()
       # Assume data contains a field "count"
       count = data.get('count', 0)
       summary = f'Automation run completed. Recorded count: {count}'
       post_to_discord(summary)
       log_to_sheet(data)
   ```

   The script pulls JSON from a webhook, extracts a numeric field, posts a short message to Discord, and logs the full payload to Google Sheets.

3. **Set up Google Apps Script for sheet logging**  
   - Open Google Sheets → Extensions → Apps Script.  
   - Paste the following function:

     ```javascript
     function doPost(e) {
       var sheet = SpreadsheetApp.getActiveSheet();
       var payload = JSON.parse(e.postData.contents);
       sheet.appendRow([payload.timestamp, payload.count, payload.description]);
       return ContentService.createTextOutput('OK');
     }
     ```

   - Deploy as a **Web App**, set “Anyone, even anonymous” access, and copy the generated URL into the Python script (`sheet_url`).

4. **Create the IFTTT applet** (free tier)  
   - Trigger: Webhook (receive a request).  
   - Action: Discord – Send a message.  
   - Limit: 5 applets per account, 30 requests per day on the free plan, which is ample for low‑to‑moderate volume.

5. **Secure secrets**  
   - In GitHub repository Settings → Secrets, add `WEBHOOK_URL`, `DISCORD_WEBHOOK`.  
   - No paid services are required; all components remain free.

## Concrete Numbers and Tools

| Component               | Free Limit                              | Used in Example |
|-------------------------|----------------------------------------|-----------------|
| GitHub Actions          | 2,000 minutes per month (public)        | 4 × 6 h = 24 min/month |
| Python
