# Zero-cost automation

# Zero-Cost Automation

I built a zero‑cost automation pipeline that moves data between services without paying for any third‑party tool. The system runs entirely on free tiers and open‑source scripts, and it can be set up in under an hour.

## Define the trigger
I chose “new email with subject *Invoice*” as the trigger. The condition is simple: when Gmail receives a message whose subject line contains the word *Invoice*, the email is considered a new invoice.

## Create a free IFTTT applet
1. Sign in to IFTTT with a free account.  
2. Create a new applet:  
   - **If This** → Gmail → “New email matching search” → set the search query to `subject:Invoice`.  
   - **Then That** → Webhooks → “Send a web request”.  
3. Configure the web request:  
   - URL: `https://<your‑glitch‑project>.glitch.me/ingest`  
   - Method: POST  
   - Content Type: `application/json`  
   - Body: `{"subject":"{{Subject}}","sender":"{{Sender}}","received_at":"{{ReceivedAt}}"}`

IFTTT’s free tier allows up to 5 applets and 1 000 actions per month, which is ample for occasional invoicing.

## Host a lightweight receiver
I deployed a tiny Node.js project on Glitch’s free tier. The project contains a single endpoint that receives the JSON payload and forwards it to a Google Sheet via the Sheets API.

**`index.js` (≈15 lines)**
```javascript
const {WebhookHandler} = require('@glitchproject/glitch');
const {google} = require('googleapis');
const fs = require('fs');

const webhook = new WebhookHandler();

webhook.on('post', async (req, res) => {
  const {subject, sender} = req.body;
  const auth = new google.auth.GoogleAuth({
    keyFile: JSON.parse(fs.readFileSync('service-account.json')),
    scopes: ['https://www.googleapis.com/auth/spreadsheets']
  });
  const sheets = google.sheets({auth});
  await sheets.spreadsheets.values.append({
    spreadsheetId: '1AbCdefGhIjKlMnOPqrSTuvwxYZ1234567890',
    range: 'Invoices!A:Z',
    valueInputOption: 'RAW',
    requestBody: {
      values: [[subject, sender, new Date().toISOString()]]
    }
  });
  res.send('OK');
});

module.exports = webhook;
```
The only cost is the free Glitch runtime, which provides 1 000 hours of execution per month. The service‑account JSON file is stored securely in Glitch’s secret manager; no external hosting fees are incurred.

## Automate periodic processing
For tasks that need a regular schedule (e.g., nightly aggregation), I use GitHub Actions. The free tier supplies 2 000 minutes of CI time per month, more than enough for a simple nightly job.

**`.github/workflows/nightly.yml`**
```yaml
name: Nightly aggregation
on:
  schedule:
    - cron: '0 2 * * *'   # runs at 02:00 UTC every day
  workflow_dispatch:
jobs:
  aggregate:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repo
        uses: actions/checkout@v3
      - name: Set up Node
        uses: actions/setup-node@v3
        with:
          node-version: '20'
      - name: Install deps
        run: npm ci
