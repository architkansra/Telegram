# Zero-cost automation

# Zero-Cost Automation: Running Workflows Without Monthly Fees

I used to manually copy form submissions from my website into a spreadsheet, then send a follow-up email to each lead. It took about 45 minutes per batch, and I inevitably missed entries. I built a replacement that costs nothing to run, and it has processed thousands of records without a single invoice.

The stack I rely on is either completely free or self-hosted on free-tier infrastructure:

- **GitHub Actions** for scheduled scripts (2,000 free minutes per month on public repositories; self-hosted runners cost nothing beyond your existing hardware)
- **n8n** self-hosted via Docker on an Oracle Cloud Always Free instance or a Raspberry Pi (visual workflow builder with 400+ integrations)
- **Google Apps Script** for moving data between Google Sheets, Gmail, and Drive (no server required)
- **SQLite** for local data storage instead of a paid database service

Here is the exact workflow I use for lead capture:

1. A website form submits data to a Google Apps Script webhook.
2. The script appends the row to a Google Sheet and sends a confirmation email using `MailApp.sendEmail()`.
3. A separate Google Apps Script trigger runs nightly, checks the sheet for new rows, and pushes them into a SQLite database on a self-hosted n8n instance.
4. n8n watches the database and posts a Slack message via an incoming webhook when a high-priority lead arrives.

Total monthly cost: $0. Time saved: roughly three hours per week. Setup time: about one afternoon.

If you want to replicate this, start with Google Apps Script. Open a Google Sheet, click Extensions > Apps Script, and paste a basic doPost function that accepts JSON and writes to the sheet. Deploy it as a web app with "Anyone" access. Connect your form's fetch endpoint to that URL. You now have a zero-cost intake pipe.

For more complex logic, install n8n with Docker:

```
docker run -it --rm \
  -p 5678:5678 \
  -v ~/.n8n:/home/node/.n8n \
  n8nio/n8n
```

Point your browser to `localhost:5678`, create a workflow with a Webhook node, and connect it to a Google Sheets node using OAuth2. The free self-hosted version places no limit on workflow executions; your only constraint is the hardware it runs on.

One honest limitation: free automation shifts the maintenance burden to you. When a self-hosted Docker container crashes after a system update, there is no support ticket to open. You check logs, restart the container, and fix the breakage yourself. I accept that trade-off because I would rather spend an hour troubleshooting than pay a monthly subscription forever.

Start with one repetitive task. Automate it for free. Add the next one only after the first runs unattended for a month.
