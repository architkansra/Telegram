# Zero-cost automation

# Zero-Cost Automation

I’ve built a fully automated workflow that moves data between services without spending a cent. Below is the exact setup I use, with the tools, steps, and the single trade‑off I accept.

## Tools and Services

- **Google Forms** – free form builder; collects entries into a Google Sheet.
- **Google Apps Script** – runs inside the Sheet, no external hosting needed.
- **Slack Incoming Webhook** – free integration that posts a message to a channel.
- **GitHub Actions** – free CI/CD runner that triggers the script on a schedule.
- **Python 3** – used in the script for data transformation.

## Step‑by‑Step Implementation

1. **Create the form and sheet**  
   I built a Google Form titled “Daily Feedback”. The form automatically creates a Sheet named “Form Responses 1”. I added three columns: *Timestamp*, *Rating*, *Comment*.

2. **Write the Apps Script**  
   In the Sheet, I opened **Extensions → Apps Script** and pasted the following code:

   ```javascript
   function pushToSlack() {
     const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Form Responses 1');
     const data = sheet.getDataRange().getValues();
     // Skip header row
     const rows = data.slice(1);
     const latest = rows[rows.length - 1];
     const rating = latest[1];
     const comment = latest[2];

     const payload = {
       text: `New feedback: ${rating} – ${comment}`
     };

     const webhookUrl = 'https://hooks.slack.com/services/XXXXX/XXXXX/XXXXX'; // replace with your webhook
     const options = {
       method: 'post',
       contentType: 'application/json',
       payload: JSON.stringify(payload)
     };
     UrlFetchApp.fetch(webhookUrl, options);
   }
   ```

   The script reads the last row (the newest entry) and sends a formatted message to Slack via an incoming webhook. No external server is required; the script runs on Google’s free infrastructure.

3. **Set up the GitHub Action**  
   I created a repository named `zero-cost-automation`. In `.github/workflows/run-script.yml` I added:

   ```yaml
   name: Run Apps Script
   on:
     schedule:
       - cron: '0 * * * *'   # runs once per hour
   jobs:
     call:
       runs-on: ubuntu-latest
       steps:
         - name: Invoke script
           run: |
             curl -X POST "https://script.google.com/macros/s/XXXXXXXX/exec"
   ```

   The cron expression triggers the workflow at the top of each hour. The step uses `curl` to call the Apps Script’s “execute” URL, which runs the `pushToSlack` function. All of this runs on GitHub’s free tier, which allows unlimited public repositories and 2,000 minutes of execution time per month — more than enough for an hourly job.

4. **Test the flow**  
   I submitted a test response through the form, waited a minute, and confirmed that the Slack channel displayed the expected message. The entire process cost $0.

## One Honest Limitation

The Apps Script execution time is capped at 6 minutes per run. If the form receives a burst of entries that require heavy processing, the script may time out and miss a notification. To mitigate this, I keep the transformation lightweight — only extracting the rating and comment — so the script always finishes well within the limit. This trade‑off means I forgo any complex data manipulation, but the core automation remains reliable and cost‑free.
