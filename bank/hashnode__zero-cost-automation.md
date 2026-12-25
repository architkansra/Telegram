# Zero-cost automation

# Zero‑Cost Automation

I’ve built a reliable workflow that runs without spending a cent, using only tools that are free for personal or small‑scale use. Below is the exact setup I follow, with the numbers and tools that make it work.

---

## 1. Choose a trigger that costs nothing

- **Google Sheets** – I keep a simple spreadsheet with a single column titled *Trigger*. When I want a task to start, I add a row and type “run”.  
- **Google Apps Script** – I attach a script to the sheet that watches for new rows. The script runs **every 5 minutes** (the smallest trigger interval Google allows for free accounts).  

*Why this works*: Google Sheets is free, the script runs on Google’s servers, and there’s no need for a separate server or paid hosting.

---

## 2. Define the action

I use **IFTTT** (free tier) to receive a webhook from the script and perform the desired task.

- **Create an applet**:  
  1. Choose “If This” → “Webhooks” → “Receive a web request”.  
  2. Name the event (e.g., *run_task*).  
  3. Choose “Then That” → the service you need (e.g., “Send an email”, “Post to Slack”, “Turn on a smart plug”).  

- **Webhook URL**: The script uses `https://maker.ifttt.com/trigger/run_task/with/key/YOUR_KEY` to fire the event.  

*Numbers*: IFTTT’s free tier allows **up to 5 applets** and **up to 1,000 service calls per month**, which is ample for personal automation.

---

## 3. Example workflow – backup a folder to Google Drive

1. **Google Apps Script** checks the sheet for the word “backup”.  
2. When found, it calls the IFTTT webhook with the folder path as a parameter.  
3. IFTTT triggers a **Google Drive** action that copies the folder to a designated backup folder.  

*Cost*: Zero. All services are free for the usage I need (less than 100 MB per month).

---

## 4. Concrete steps you can copy

```text
Step 1: Create a Google Sheet with a column named "Trigger".
Step 2: Open the sheet, click Extensions → Apps Script.
Step 3: Paste the following script (adjust the webhook URL and event name):

function checkTrigger() {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Sheet1');
  const rows = sheet.getDataRange().getValues();
  for (let i = 1; i < rows.length; i++) {
    if (rows[i][0] === 'run') {
      const folder = rows[i][1]; // second column holds the folder path
      const url = 'https://maker.ifttt.com/trigger/run_task/with/key/YOUR_KEY?value1=' + encodeURIComponent(folder);
      UrlFetchApp.fetch(url);
      sheet.getRange(i + 1, 1).setValue('processed'); // mark as done
    }
  }
}
```

```text
Step 4: In IFTTT, create an applet:
  - If This: Webhooks – Receive a web request named "run_task"
  - Then That: Choose the action you need (e.g., Send an email, Post to Slack)
Step 5: Test by adding a row with "run" and the target path. Verify the action fires.
```

---

## 5. One honest limitation

The free tier of IFTTT caps the number of service calls at **1,000 per month**. If you exceed that, the applet stops working until the next month. To avoid hitting the limit, I keep the frequency low (once per day per task) and monitor the usage dashboard. This trade‑off means the system is not suitable for high‑volume, continuous automation without a paid plan.

---

## 6. Why this approach feels solid

- **No subscription fees** – everything runs on free tiers.  
- **Transparent numbers** – you can see exactly how many triggers and actions you have left.  
- **Simple to audit** – the Google Sheet provides a clear log of what was processed.  

By sticking to these free services and keeping an eye on the monthly limits, I achieve fully automated tasks without spending a dime. The same pattern can be adapted to other triggers (RSS feeds, GitHub commits, Telegram messages) as long as a free integration exists.
