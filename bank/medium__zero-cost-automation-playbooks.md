# Zero-cost automation playbooks

# Zero-Cost Automation Playbooks I Actually Run

I don't pay for automation. Not because I'm cheap, but because most of the repetitive work I need done—moving form responses into spreadsheets, syncing files between folders, pinging me when a site goes down—runs fine on free tiers if you know where the limits are. I've been running these playbooks for years without entering a credit card.

## Playbook 1: The Lead Capture Router

**Tools:** Google Forms, Google Apps Script, Gmail  
**Cost:** $0  
**Setup time:** About 5 minutes

I use this whenever I need to collect responses and notify someone immediately without paying for a middleman.

1. Create a Google Form with the fields you need.
2. Click the three-dot menu in the form editor and choose **Script editor**.
3. Replace the default code with a bound script that reads the form response and sends an email:

```javascript
function onFormSubmit(e) {
  var name = e.namedValues['Name'][0];
  var email = e.namedValues['Email'][0];
  var message = e.namedValues['Message'][0];
  
  MailApp.sendEmail({
    to: 'your@email.com',
    subject: 'New form submission from ' + name,
    body: 'Email: ' + email + '\n\nMessage: ' + message
  });
}
```

4. In the Apps Script editor, click the clock icon (**Triggers**) and add a new trigger: `onFormSubmit`, event type **From form**, event **On form submit**.
5. Submit a test response to confirm the email arrives.

This handles roughly 50 submissions per day without any issues. The trade-off is that it lives inside your Google account, so if you lose access to that account, the automation disappears with it.

## Playbook 2: The Self-Hosted Workflow Engine

**Tools:** n8n, Docker, an Always Free cloud instance or a Raspberry Pi  
**Cost:** $0  
**Setup time:** 30 to 60 minutes

When I need more than a simple script—say, watching a folder for new files and uploading them to a different service—I self-host n8n. It is a visual workflow tool that lets you connect nodes without writing much code.

1. Provision a free-tier virtual machine (2 GB RAM, ARM or AMD).
2. Install Docker and Docker Compose.
3. Create a `docker-compose.yml` file for n8n and run `docker compose up -d`.
4. Open the n8n UI, create a Telegram bot credential, and build a workflow: **Cron Trigger** → **HTTP Request** → **Telegram Node**.
5. Set the cron to run every 15 minutes and test with a dummy payload.

On a free cloud instance, this runs continuously at no cost. The honest limitation: you are the operations team. If the instance reboots or Docker stops, the workflow stops until you fix it. There is no support ticket to open.

## Playbook 3: The Scheduled Data Sync

**Tools:** GitHub Actions, Python, Google Sheets API  
**Cost:** $0  
**Setup time:** 20 minutes

I use this to pull data from an API and write it into a Google Sheet on a schedule. It is useful for dashboards that need fresh numbers but do not justify a paid integration platform.

1. Create a private GitHub repository.
2. Add a Python script that fetches data from your source API and appends rows to a Google Sheet using the Sheets API.
3. Store your credentials as GitHub Secrets (`SHEETS_CREDENTIALS`, `API_KEY`).
4. Add a `.github/workflows/sync.yml`
