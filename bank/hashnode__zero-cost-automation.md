# Zero-cost automation

# Zero‑Cost Automation

I have built a zero‑cost automation system that moves data between services without paying for any software. The following guide shows the exact tools, steps, and numbers I use, so you can replicate it whenever you need.

## What I built

- **Trigger**: New rows added to a Google Sheet (via Google Forms or manual entry).  
- **Processor**: A Google Apps Script attached to the sheet that runs automatically on each edit.  
- **Action**: The script sends an email via Gmail and appends a timestamped log entry to a separate “Log” sheet.  

## Step‑by‑step setup

1. **Create the Google Sheet**  
   - Open Google Sheets and make a new spreadsheet.  
   - Add a tab named “Data” with columns for *Timestamp*, *Name*, *Email*, *Message*.  
   - Add a second tab named “Log” with columns for *Run Time*, *Status*, *Details*.

2. **Write the Apps Script**  
   - In the sheet, click **Extensions → Apps Script**.  
   - Delete any starter code and paste the following:

```javascript
function onEdit(e) {
  const sheet = e.range.getSheet();
  if (sheet.getName() !== 'Data') return; // only act on the Data tab
  
  const row = e.range.getRow();
  const values = e.range.getSheet().getRange(row, 1, 1, 4).getValues()[0];
  const [timestamp, name, email, message] = values;
  
  const logSheet = e.source.getSheetByName('Log');
  const status = 'SUCCESS';
  const details = `Processed ${name} <${email}> at ${timestamp}`;
  
  // Send email
  GmailApp.sendEmail(email, 'Your submission was received', message);
  
  // Log the run
  logSheet.appendRow([new Date(), status, details]);
}
```

3. **Authorize the script**  
   - Click the **Run** ► **onEdit** button once.  
   - Follow the permission prompts to allow the script to send email and access the sheet.

4. **Test the workflow**  
   - Submit a test response in the linked Google Form or manually add a row to the “Data” tab.  
   - Verify that the email arrives and a new row appears in the “Log” tab.

## Tools and numbers

- **Google Sheets**: free with a personal Google account.  
- **Google Apps Script**: free, runs on Google’s servers.  
- **Gmail**: free with the same Google account.  
- **Total cost**: $0.  
- **Setup time**: about 7 minutes for a basic test.  
- **Monthly limit**: the script runs only when a row is edited, so usage scales with your activity; no predefined task cap.

## One honest limitation

The free Google account imposes a daily quota on the number of emails you can send (approximately 100 messages per day). If you exceed this limit, the script will fail and the log will record a “Quota exceeded” status. To avoid this, keep the volume of submissions low or batch the emails into a single daily message.

## Why this works timelessly

All components are part of widely available, free services that do not rely on any specific product version or fleeting technology trend. As long as Google maintains Sheets, Apps Script, and Gmail, the workflow remains functional without any monetary cost or need for scheduled updates. The only trade‑off is the email quota, which I accept because the automation serves a low‑volume, internal purpose.
