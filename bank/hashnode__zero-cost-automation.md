# Zero-cost automation

# Zero‑Cost Automation That Works Anywhere

I built a zero‑cost automation pipeline that runs without any subscription fees. The system watches a Google Sheet for new entries, processes the data, and posts the result to a Discord channel. Below are the concrete details, tools, and steps I used, along with the single limitation I accept.

## Tools and Setup

- **Google Sheet** – free, used as the trigger source. I created a sheet with three columns: *ID*, *Message*, *Status*.
- **Google Apps Script** – the free scripting environment attached to the sheet. I wrote a script that runs on a time‑driven trigger (every 15 minutes) and checks for rows where *Status* is “pending”.
- **Python 3** – installed locally on my machine. I used the `gspread` library (free) to read and write the sheet, and the `requests` library (free) to call the Discord webhook.
- **Discord webhook** – a free URL that accepts POST requests. I generated it in the Discord server settings and stored it as an environment variable on my machine.
- **Cron** – the built‑in scheduler on my Linux workstation. I added a line to run the Python script every 15 minutes: `*/15 * * * * /usr/bin/python3 /home/user/automation/run.py`.

## Step‑by‑Step Workflow

1. **Create the sheet** – I opened Google Sheets, made a new spreadsheet, and set up the three columns mentioned above.
2. **Write the Apps Script** – In the sheet, I opened *Extensions → Apps Script* and added the following code snippet:

   ```javascript
   function checkPending() {
     const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Sheet1');
     const data = sheet.getDataRange().getValues();
     for (let i = 1; i < data.length; i++) {
       if (data[i][2] === 'pending') {
         const row = data[i];
         const message = row[1];
         // Write back to mark as processed
         sheet.getRange(i + 1, 3).setValue('sent');
         // Call a webhook (optional) – here we just log
         console.log('Sending:', message);
       }
     }
   }
   ```

   The script runs automatically every 15 minutes because I set a time‑driven trigger in the Apps Script UI.

3. **Create the Python script** – I placed the following file at `/home/user/automation/run.py`:

   ```python
   import os
   import gspread
   from oauth2client.service_account import ServiceAccountCredentials
   import requests

   # Load credentials from a JSON file (free)
   scope = ['https://spreadsheets.google.com/feeds',
            'https://www.googleapis.com/auth/drive']
   creds = ServiceAccountCredentials.from_json_keyfile_name('creds.json', scope)
   client = gspread.authorize(creds)

   # Open the sheet
   sheet = client.open('ZeroCostAutomation').worksheet('Sheet1')

   # Pull pending rows
   records = sheet.get_all_records()
   for rec in records:
       if rec['Status'] == 'pending':
           message = rec['Message']
           # Send to Discord
           webhook_url = os.getenv('DISCORD_WEBHOOK')
           payload = {"content": message}
           response = requests.post(webhook_url, json=payload)
           if response.status_code == 200:
               # Mark as sent
               row = int(rec['ID']) + 1
               sheet.update_cell(row, 3, 'sent')
   ```

   The script
