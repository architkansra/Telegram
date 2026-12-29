# Zero-cost automation

# Automating Repetitive Tasks at Zero Cost

I used to spend Friday afternoons copying rows from one spreadsheet into another, then emailing the result to three people. It took forty minutes every week. I looked at automation platforms, saw monthly subscription prices, and closed the tabs. Eventually I rebuilt the same workflow using only free tiers and open-source tools I already had access to.

## The stack I rely on

I do not pay for automation. My stack consists of:

- **GitHub Actions** — free compute minutes for public repositories and a monthly allowance for private ones.
- **Google Apps Script** — free with a Google account, good for spreadsheet and Gmail tasks.
- **n8n** — self-hosted workflow tool; free if you run it on your own hardware or server.
- **Cron** — built into Linux and macOS. Windows users can use Task Scheduler.
- **Python 3** — standard library only, no paid packages required.

## Example 1: A scheduled backup with GitHub Actions

I have a folder of exported CSVs that I needed copied to a remote repository every night. Instead of doing it manually, I added this file to my repo at `.github/workflows/nightly-backup.yml`:

```yaml
name: Nightly Backup
on:
  schedule:
    - cron: '0 2 * * *'
  workflow_dispatch:

jobs:
  backup:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Create archive
        run: tar -czf backup-$(date +\%F).tar.gz data/
      - name: Push archive
        run: |
          git config user.name "github-actions"
          git config user.email "github-actions@github.com"
          git add backup-*.tar.gz
          git commit -m "Nightly backup $(date +\%F)" || echo "No changes"
          git push
```

The `cron` expression `0 2 * * *` means the job runs at 02:00 UTC every day. I do not touch it once it is merged. The only cost is the repository storage and the free minutes GitHub provides.

## Example 2: Emailing a spreadsheet summary with Google Apps Script

For a different project, I needed a weekly summary emailed from a Google Sheet. I opened the sheet, clicked Extensions > Apps Script, and pasted this function:

```javascript
function sendWeeklySummary() {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();
  const lastRow = sheet.getLastRow();
  const data = sheet.getRange(1, 1, lastRow, 4).getValues();
  
  let body = "Weekly data summary:\n\n";
  for (let i = 1; i < data.length; i++) {
    body += data[i].join(" | ") + "\n";
  }
  
  MailApp.sendEmail({
    to: "team@example.com",
    subject: "Weekly Summary",
    body: body
  });
}
```

I set a trigger in the Apps Script clock icon to run this every Monday morning. It costs nothing beyond the Google account I already use.

## Example 3: Self-hosted n8n for multi-step logic

When a workflow needed conditional logic—if a form submission contains "urgent," send a Slack message; otherwise, add a row to Airtable—I installed n8n on a small VPS I already paid for for other projects. n8n is free to self-host. I built the workflow visually, connected the webhook trigger, and pointed my form at the n8n URL. Because I host it myself, there are no per-task fees.

## One honest limitation

Free tiers and self-hosting shift the burden
