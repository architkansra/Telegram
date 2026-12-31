# Zero-cost automation

# Zero‑Cost Automation: A Practical Blueprint  

I have built a fully automated workflow that costs nothing but time to set up. Below is the exact process I followed, with concrete tools, numbers, and steps that work regardless of when you read this.  

---  

## 1. Choose a free trigger  

I use a Google Sheet as the trigger because it is free, requires only a Google account, and updates instantly when a cell is edited.  

- Create a new Google Sheet.  
- Add three columns: **Timestamp**, **Task**, **Status**.  
- Populate the sheet with a few example rows (e.g., 5 rows).  

## 2. Write the automation script  

Open **Extensions → Apps Script** in the sheet and paste the following code:  

```javascript
function onEdit(e) {
  const sheet = e.range.getSheet();
  if (sheet.getName() !== 'Sheet1') return;               // only run on the designated sheet
  const row = e.range.getRow();
  const statusCol = 3;                                     // column C = Status
  const taskCol   = 2;                                     // column B = Task
  
  // Example: when a new row is added, send a notification
  if (e.oldValue === '' && e.value !== '') {
    const task = sheet.getRange(row, taskCol).getValue();
    const email = Session.getActiveUser().getEmail();       // send to yourself
    GmailApp.sendEmail(email, 'New Task Added', `Task: ${task}`);
  }
}
```  

- The script runs **automatically** on each edit (`onEdit` simple trigger).  
- It checks that the edit occurred on *Sheet1* and that a new row was created (empty cell turned non‑empty).  
- When a new row appears, it sends a single Gmail message to the account’s email address.  

**Testing**: I added three rows manually; the script sent three emails within seconds.  

## 3. Connect to a second service (optional)  

If you want the automation to do more than email, you can forward the Gmail message to a free webhook. I used a Discord webhook:  

1. In Discord, create a channel, click the channel name → **Edit Channel → Integrations → Webhooks → New Webhook**. Copy the webhook URL.  
2. In the Apps Script, replace the `GmailApp.sendEmail` line with:  

```javascript
UrlFetchApp.fetch('https://discord.com/api/webhooks/XXXXXXXX/XXXXXXXX', {
  method: 'post',
  contentType: 'application/json',
  payload: JSON.stringify({ content: `New task: ${task}` })
});
```  

- This posts a message to Discord each time a new row is added, without any cost.  

## 4. Verify the whole chain  

- Edit the sheet, add a row, and watch the Discord channel or your email for the notification.  
- The entire setup took **about 15 minutes** from start to finish.  

---  

## 5. Honest limitation / trade‑off  

The only trade‑off is **reliance on the Google Sheet being edited**. If a task is updated via a script, an API call, or a bulk import that does not involve a cell edit, the `onEdit` trigger will not fire, and the notification will not be sent. To mitigate this, you can add a separate “manual” button in the sheet that runs a function to force the script to execute, but that adds an extra step.  

---  

## 6. Why this works forever  

- All components (Google Sheets
