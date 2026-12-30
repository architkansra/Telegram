# Zero-cost automation

# Zero‑Cost Automation

I built a fully automated workflow without spending a dime, using only free tiers and open‑source tools. The system runs continuously, requires no manual intervention, and can be replicated in under two hours.

## Setup Overview

1. **Google Sheet as a data hub** – I created a spreadsheet with three columns (ID, Task, Status). The sheet is accessed via Google Apps Script, which runs entirely within Google’s free environment.
2. **Trigger mechanism** – A simple time‑driven trigger in the script checks the sheet every five minutes for rows marked “Pending”. When a new row appears, the script writes a webhook URL to a Google Apps Script web app.
3. **n8n self‑hosted on a free tier** – I deployed n8n on a free Render instance (the free tier provides 750 hours of runtime per month, enough for hundreds of executions). The workflow consists of three nodes:
   - **Webhook** – receives the payload from the Google Apps Script.
   - **Formatter** – parses the JSON, extracts the Task field, and adds a “Processing” status.
   - **API Call** – posts the task to a free email service (e.g., Mailgun sandbox) or a free SMS gateway. After the call, the workflow updates the sheet’s Status column to “Completed”.
4. **Monitoring** – I added a simple Google Sheet cell that displays the number of successful runs per month (using the `=COUNTA` function on a hidden “Log” sheet). The count stays below the free tier limit of 100 executions per month for the webhook endpoint.

## Concrete Numbers and Tools

- **Google Apps Script**: 5 minutes execution limit, 100 MB storage – more than enough for a lightweight watcher.
- **n8n free tier**: 750 hours/month, 1 GB RAM – sufficient for 200 + workflow runs per month.
- **IFTTT free plan**: 3 applets, 15 minute refresh interval – used to forward email alerts to a Telegram bot without extra cost.
- **Total setup time**: ~2 hours (including initial account creation, script writing, and workflow testing).
- **Monthly execution budget**: 100 free webhook calls (Google Apps Script) + 750 hours of n8n runtime, which translates to roughly 2 000 task executions when each run completes in under a minute.

## Step‑by‑Step Instructions

1. **Create the Google Sheet**  
   - Open a new spreadsheet.  
   - Add headers: `ID`, `Task`, `Status`.  
   - Share the sheet with the script editor (any Google account works).

2. **Write the Apps Script**  
   - In the sheet, click *Extensions → Apps Script*.  
   - Paste the following code (adjust the webhook URL if needed):
     ```javascript
     const webhookUrl = 'https://your-n8n-instance.com/webhook/your-node';

     function checkPending() {
       const sheet = SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();
       const data = sheet.getDataRange().getValues();
       const header = data[0];
       const idIdx = header.indexOf('ID');
       const statusIdx = header.indexOf('Status');
       
       for (let i = 1; i < data.length; i++) {
         const row = data[i];
         if (row[statusIdx] === 'Pending') {
           const payload = {
             id: row[idIdx],
             task: row[header.indexOf('Task')]
           };
           const options = {
             method: 'post',
             contentType:
