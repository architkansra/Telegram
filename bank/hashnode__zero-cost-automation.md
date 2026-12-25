# Zero-cost automation

# Zero‑Cost Automation

I have built a fully zero‑cost automation pipeline that moves data between services, posts notifications, and runs periodic jobs without spending a cent. Below is the exact setup I use, the tools I rely on, and the steps I follow.

## My core stack (all free)

- **Google Apps Script** – runs inside a Google Sheet, free with any Google account.  
- **GitHub Actions** – provides 2,000 free minutes per month for public repositories; private repos get 500 minutes for free.  
- **IFTTT** – free tier lets me create up to three active applets, each with unlimited runs.  
- **Discord webhook** – a simple URL that accepts HTTP POSTs; no cost to use.  
- **cron** – built‑in on any Linux box; I run it on a free tier of Oracle Cloud which offers a always‑free compute instance.

## Step‑by‑step workflow example

1. **Create a Google Form** for data entry.  
2. **Link the form to a Google Sheet**; the sheet automatically creates a tab called “Form Responses 1”.  
3. **Open the sheet’s script editor** and paste the following Apps Script code:

```javascript
function checkAndPost() {
  const sheet = SpreadsheetApp.getActive().getSheetByName('Form Responses 1');
  const rows = sheet.getDataRange().getValues();
  const lastRow = rows.length;
  // Assume new data starts after the header row
  for (let i = 2; i <= lastRow; i++) {
    const row = rows[i - 1];
    const payload = {
      content: `New entry: ${row[0]} – ${row[1]}`
    };
    const options = {
      method: 'post',
      payload: JSON.stringify(payload),
      headers: { 'Content-Type': 'application/json' }
    };
    UrlFetchApp.fetch('https://discord.com/api/webhooks/XXXXXX/YYYYY', options);
  }
}
```

4. **Create a time‑driven trigger**: In the script editor, click “Triggers”, add a new trigger, choose `checkAndPost`, and set the event source to “Time‑driven” with a “Minutes timer” every 5 minutes. The trigger runs without any charge.

5. **Set up a GitHub Action** to process the same data when a new row appears. Create a file `.github/workflows/process.yml` with:

```yaml
name: Process new rows
on:
  schedule:
    - cron: '*/5 * * * *'
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repo
        uses: actions/checkout@v3
      - name: Run Python script
        run: |
          python3 process.py
```

6. **Write `process.py`** (kept in the repo) to fetch the latest rows via the Google Sheets API (using a service account with read‑only permission) and then call the Discord webhook via `requests.post`. The action consumes less than 1 minute per run, well within the free minute quota.

7. **Add an IFTTT applet**: “If new row added to Google Sheet, then send a push notification to my phone.” The applet runs instantly and costs nothing.

## One honest limitation

The free minute quota on GitHub Actions can become a bottleneck if the script needs to run more than a few times per hour. When I exceed the 2,000‑minute monthly limit, the workflow stops until the next month, which means the automation pauses until I manually intervene or reduce the frequency. This trade‑off is acceptable for my low‑volume use
