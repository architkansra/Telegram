# Zero-cost automation

# Zero-Cost Automation  

I’ve built a reliable zero‑cost automation pipeline that runs continuously without any subscription fees. The system uses only free services and a few lines of code, and it can be adapted to many simple tasks.

## The Core Setup  

1. **Trigger** – I monitor a specific folder in Google Drive. Whenever a new CSV file appears, a Google Apps Script is activated.  
2. **Script Engine** – The script lives in Google Apps Script, which is free with any Google account. It runs on a time‑driven trigger set to check the folder every 5 minutes.  
3. **Processing Logic** – Inside the script I read the CSV, parse the first numeric column, calculate a running total, and write the result to a designated Google Sheet.  
4. **Notification** – After writing the result, the script sends an email via the built‑in Gmail service, using a template I created. No external email service is required.  
5. **Optional Follow‑Up** – I added a simple IFTTT applet that posts a short text to a personal Slack channel when the email is sent, giving me an instant visual cue without extra cost.

## Tools and Numbers  

- **Google Drive** – 15 GB free storage, sufficient for hundreds of small CSV files.  
- **Google Apps Script** – Executes up to 90 seconds per run; my script uses less than 30 seconds, well within the limit.  
- **Google Sheets** – Holds the aggregated data; I have 5 GB of free storage, enough for millions of rows.  
- **Gmail** – Unlimited sending for personal accounts; the script sends one email per file, typically under 1 KB.  
- **IFTTT** – Free tier allows up to 3 applets; I use one for the Slack notification.  

All components are accessed through a web browser, and no local software installation is required.

## Step‑by‑Step Implementation  

1. Create a new Google Sheet and note its ID (the long string in the URL).  
2. Open Google Drive, upload a test CSV file to a folder named “AutomationInput”.  
3. In the Script editor, write a function that uses `DriveApp.getFolderById()` to locate “AutomationInput”, then `getFiles()` to list new files.  
4. Parse the CSV with `Utilities.parseCsv()` and extract the numeric column.  
5. Append the calculated value to the target sheet using `sheet.appendRow([value])`.  
6. Send an email with `MailApp.sendEmail(recipient, subject, body)`.  
7. Save the script and set a trigger: “Time‑driven → Minutes timer → Every 5 minutes”.  

The entire workflow runs without any monetary outlay; the only requirement is a Google account.

## Honest Limitation  

The free tier of Google Apps Script caps execution time at 90 seconds per run. If a CSV file contains extremely large datasets, the script may exceed this limit and stop processing. In that case, I split the file into smaller chunks before upload, which adds a manual step but keeps the automation cost‑free.

---  

This zero‑cost automation recipe can be reproduced with any free cloud storage and a simple script, making it a practical backup solution that remains effective months or years after its creation.
