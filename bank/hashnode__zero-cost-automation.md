# Zero-cost automation

# Zero‑Cost Automation: A Practical Guide

I built a zero‑cost automation pipeline that moves data from a public API into a spreadsheet, then notifies me via email—all without spending a cent. Below is the exact setup I used, with concrete steps, tools, and numbers you can replicate.

## 1. Collect data with Google Apps Script

1. Open a new Google Sheet and create a tab named **Data**.  
2. In the sheet menu, choose **Extensions → Apps Script**.  
3. Replace the default code with the script below:

```javascript
function fetchAndAppend() {
  const url = "https://api.publicapis.org/entries"; // example public API
  const response = UrlFetchApp.fetch(url);
  const json = JSON.parse(response.getContentText());
  const entries = json.entries;

  const sheet = SpreadsheetApp.getActive().getSheetByName("Data");
  entries.forEach(entry => {
    const row = [
      entry.category,
      entry.description,
      entry.authors,
      entry.link
    ];
    sheet.appendRow(row);
  });
}
```

4. Save the project and click the clock icon to add a **time‑driven trigger** that runs `fetchAndAppend` **every hour**. No cost is incurred; the script runs inside Google’s free quota.

## 2. Transform and route data with n8n (self‑hosted)

1. Deploy n8n on a free‑tier cloud instance (e.g., Railway or Render). The open‑source version is completely free.  
2. Create a new workflow with the following nodes:

- **Google Sheets** node: set to **Read** and select the **Data** tab.  
- **JSON Parse** node: parse the `link` field if needed.  
- **Email** node: configure with your personal email address; map the parsed fields into the email body.  

3. Connect the **Google Sheets** node to the **Email** node. Save the workflow; n8n will execute it each time new rows appear (triggered by the Apps Script’s write).

## 3. Schedule the whole process with GitHub Actions (free)

1. Create a new repository (private or public) and add a file `.github/workflows/automation.yml`:

```yaml
name: Run Automation

on:
  schedule:
    - cron: '0 * * * *'   # runs at the top of every hour

jobs:
  automation:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repo
        uses: actions/checkout@v3

      - name: Set up Node
        uses: actions/setup-node@v3
        with:
          node-version: '20'

      - name: Install n8n
        run: npm install -g n8n

      - name: Start n8n in background
        run: n8n start --silent &

      - name: Wait for n8n
        run: sleep 10

      - name: Trigger n8n workflow via HTTP request
        run: curl -X POST https://your-n8n-instance.com/wegner/workflows/1/execute
```

2. Replace `https://your-n8n-instance.com` with the URL of your n8n deployment.  
3. The workflow runs **once per hour** via the cron schedule, fetching any new rows added by the Apps Script and passing them to n8n, which then sends the email.

## 4. Concrete numbers and tools used

- **Google Sheets**: free, unlimited rows for personal use.  
- **Google Apps Script**: 90 minutes of execution time per day, more than enough for a few API calls.  
- **n8n**: open‑source,
