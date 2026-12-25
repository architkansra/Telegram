# Zero-cost automation

# Zero-Cost Automation: My Free Stack for Repetitive Tasks

I used to spend Friday afternoons copying numbers from a spreadsheet into an email, then copying that email into a task list. It took twenty minutes, and I forgot it at least twice a month. I built a system to handle it without spending money, and I have not touched that workflow manually in years.

## The rules I follow

Zero-cost automation only works if the tools are actually free forever, not just free for a trial. I stick to three criteria:

1. No credit card required to sign up.
2. The free tier has no expiration date.
3. I can run it on hardware I already own or on a service with a permanent free tier.

My stack consists of Google Apps Script, GitHub Actions, and a self-hosted instance of n8n running on a Raspberry Pi. All three cost me nothing beyond electricity and internet, which I already pay for.

## A concrete example: the weekly summary

Here is the exact automation I use for that old spreadsheet-to-email task.

**The setup**
- A Google Sheet with columns for date, task, hours, and notes.
- A Google Apps Script project bound to that sheet.
- A time-driven trigger set to run every Monday morning.

**The script**
```javascript
function sendWeeklySummary() {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();
  var data = sheet.getDataRange().getValues();
  var rows = data.slice(1); // skip header
  
  var body = "Weekly summary:\n\n";
  rows.forEach(function(row) {
    body += row[0] + " | " + row[1] + " | " + row[2] + " hours | " + row[3] + "\n";
  });
  
  MailApp.sendEmail({
    to: "me@example.com",
    subject: "Weekly Summary",
    body: body
  });
}
```

**The trigger**
Inside the Apps Script editor, I click Triggers, add a new trigger for `sendWeeklySummary`, choose time-driven, select week timer, and pick Monday. The script runs, reads the sheet, assembles a plain-text email, and sends it through Gmail. Total cost: zero.

## GitHub Actions for code-based jobs

For tasks that need a full programming language, I use GitHub Actions. A public repository gets 2,000 minutes of compute time per month on the free plan, which is more than enough for personal automation.

One workflow I run checks a public API for price changes. If the price drops below a threshold, it opens an issue in the repository and sends me a notification. The workflow file looks like this:

```yaml
name: Price Check
on:
  schedule:
    - cron: '0 8 * * *'
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Run check
        run: python check_price.py
        env:
          API_KEY: ${{ secrets.API_KEY }}
```

The `cron` syntax means the job runs at 8:00 UTC every day. I store sensitive keys in GitHub Secrets, never in the code itself.

## Self-hosted n8n for visual workflows

When I need to connect more than two services, I use n8n. I run it in Docker on a Raspberry Pi that sits on my desk. Because it is self-hosted, there are no per-execution fees and no account limits.

A typical workflow: watch a specific Gmail label, parse the attachment, upload it to a personal Nextcloud instance, and post a message to a private Matrix room. I built it once, and it runs continuously. The only maintenance is updating the Docker image occasionally.
