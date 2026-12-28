# Zero-cost automation

# Zero-Cost Automation: My $0 Stack

I used to pay $29 a month for a workflow tool that moved form submissions into a spreadsheet and sent a Slack message. I canceled it after I rebuilt the same pipeline for zero dollars using tools I already had access to. The replacement has run for over a year without a missed trigger.

Here is how I approach zero-cost automation, the specific stack I use, and where it breaks down.

## The rule I follow

Before I automate anything for free, I ask one question: does this task run on a schedule or react to an event? 

- **Scheduled tasks** (run every day, every hour, every Monday) fit well in cron-based tools.
- **Event-based tasks** (new email, new spreadsheet row, new GitHub issue) fit well in trigger-based tools.

If the task does not happen at least once a week, I do not automate it. The setup time costs more than the manual work.

## My zero-cost stack

I combine three layers depending on what the job needs.

### 1. GitHub Actions for scheduled scripts

GitHub Actions gives 2,000 free minutes per month for private repositories. That is enough for a small Python script to run daily or hourly without touching a credit card.

I keep a private repo called `automation-scripts`. Inside, there is a `.github/workflows/` folder with a YAML file that looks like this:

```yaml
name: Daily Report
on:
  schedule:
    - cron: '0 9 * * *'
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Execute script
        run: python send_reminder.py
        env:
          SMTP_PASSWORD: ${{ secrets.SMTP_PASSWORD }}
```

The script reads a CSV of unpaid invoices, filters anything older than 14 days, and sends an email through an SMTP server. GitHub handles the server, the uptime, and the scheduling. My only cost is the time I spent writing the script.

### 2. n8n self-hosted for visual workflows

When I need a visual builder instead of code, I run n8n in Docker on an old laptop that sits on my home network. The community edition is free and open source.

One workflow I run watches a Google Sheet for new rows. When a row appears, n8n:
1. Reads the customer name and email.
2. Checks if the email domain matches a blocklist.
3. Sends a welcome email through an SMTP node.
4. Adds a row to a second Google Sheet marked "processed."

Because it is self-hosted, there are no execution limits. The trade-off is that if the laptop loses power or the Docker container crashes, the workflow stops until I restart it.

### 3. Google Apps Script for in-app triggers

For tasks that live entirely inside Google Workspace, I use Google Apps Script. It runs on Google's servers and is triggered by events inside Sheets, Forms, or Calendar.

I have a script bound to a Google Form that captures support requests. On form submit, the script:
- Reads the form response.
- Creates a folder in Google Drive named after the requester.
- Saves any file attachments to that folder.
- Sends a confirmation email using `MailApp.sendEmail()`.

The entire setup took one afternoon and costs nothing beyond a standard Google account.

## A concrete example: invoice follow-up

This is the exact flow I run every Monday morning:

1. A Python script connects to a shared Google Sheet via
