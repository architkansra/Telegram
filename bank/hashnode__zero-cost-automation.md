# Zero-cost automation

# Zero-Cost Automation

I’ve built a reliable zero‑cost automation pipeline that runs continuously without any subscription fees. The system uses only free tiers and self‑hosted scripts, so it can be reproduced by anyone with a modest amount of technical comfort.

## Core Components

1. **Google Apps Script** – I wrote a script that watches a Google Sheet for new rows. The script runs on a simple trigger that fires every five minutes. It parses the row data, formats an email, and sends it through Gmail. No external services are required, and the script stays well within Google’s free quota.

2. **Zapier Free Plan** – For tasks that need to connect multiple apps, I use Zapier’s free tier (up to 100 tasks per month). I created three Zaps:
   - **Sheet → Gmail** – moves completed rows from the sheet to an archive tab and triggers an email.
   - **Gmail → Slack** – posts a short summary to a private Slack channel whenever the script sends a message.
   - **Google Calendar → Google Docs** – when a new event is added to the calendar, a template doc is generated automatically.

   Each Zap averages 30 tasks per month, keeping the total under the 100‑task ceiling.

3. **n8n Self‑Hosted on Railway Free Tier** – I deployed n8n on Railway’s free plan, which gives 500 MB storage and 1 GB of outbound bandwidth at no cost. The workflow pulls data from a public API (for example, a weather API that returns JSON), transforms it, and writes the result to a Google Sheet. Because n8n runs on a container, I can add as many nodes as needed without paying for additional compute.

4. **GitHub Actions** – For periodic clean‑up jobs, I set up a GitHub Action that runs on a schedule (cron syntax) once a day. The action executes a short Python script that deletes rows older than 90 days from the Google Sheet using the Google Sheets API. The action consumes less than 200 minutes of compute per month, staying within the free tier limits.

## Step‑by‑Step Implementation

1. **Create the Google Sheet** – Set up columns for “ID”, “Title”, “Content”, “Status”. Freeze the header row for easy reference.

2. **Write the Apps Script** – In the script editor, add a function `checkRows()` that:
   - Retrieves all rows where “Status” equals “Pending”.
   - For each row, constructs a personalized email body.
   - Calls `MailApp.sendEmail()` with the appropriate recipient address.
   - Updates the “Status” field to “Sent”.

   Add a time‑based trigger: `ScriptApp.newTrigger('checkRows').timeBased().everyMinutes(5).create();`

3. **Build Zaps in Zapier** – Choose “Google Sheets” as the trigger app and select “New Spreadsheet Row”. Connect your Gmail account for the “Send Email” action. Test with a sample row, then turn the Zap on. Repeat for Slack and Calendar triggers.

4. **Deploy n8n** – Sign up for a free Railway account, create a new project, and select the n8n Docker image. In the workflow editor:
   - Add an “HTTP Request” node to fetch data from the chosen API.
   - Use a “Function” node to map API fields to the sheet columns.
   - Connect a “Google Sheets” node to append the new row.
   - Set the workflow to run on a “Cron” schedule (e.g., every hour).

5. **Configure GitHub Actions** – In the repository, add a file `.github/workflows/cleanup.yml`:
