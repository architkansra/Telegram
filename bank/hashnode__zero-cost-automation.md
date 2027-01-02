# Zero-cost automation

# Zero‑Cost Automation

I’ve built a reliable workflow that runs entirely on free services. Below is the exact setup I use, with the tools, steps, and numbers that make it work every time.

## The core components

| Component | Free service | What it does | Key numbers |
|-----------|--------------|--------------|-------------|
| Data store | Google Sheets | Holds the trigger rows and status flags | Unlimited cells, 5 MB per file (more than enough for most lists) |
| Event listener | Google Apps Script | Detects when a new row is added and runs a function | Execution time capped at 6 minutes per run |
| Notification | Gmail (built‑in) | Sends an email when the script fires | No cost, up to 2 000 emails/day for personal accounts |
| Optional push | Slack Incoming Webhook | Posts a short message to a channel | Free tier allows 10 000 messages/month |

All of these services are free for standard personal or small‑team usage. No credit card is required.

## Step‑by‑step implementation

1. **Create the sheet**  
   - Open Google Sheets and make a new spreadsheet called *Automation Log*.  
   - Add columns: `Timestamp`, `Task`, `Status`, `Result`.  
   - The `Timestamp` column will be filled automatically; the other columns are filled manually or by the script.

2. **Open the script editor**  
   - In the sheet, click **Extensions → Apps Script**.  
   - Delete any starter code and paste the script below.

3. **Paste the script**  
   ```javascript
   function onFormSubmit(e) {
     // e.range is the cell that triggered the function
     var sheet = e.source.getActiveSheet();
     var row = e.range.getRow();
     
     // Grab the task description from column B (adjust if needed)
     var task = sheet.getRange(row, 2).getValue();
     
     // Example: send an email
     MailApp.sendEmail({
       to: "myname@example.com",
       subject: "New task logged: " + task,
       body: "A new row was added at " + sheet.getRange(row, 1).getValue() + ". Task: " + task
     });
     
     // Mark the row as processed
     sheet.getRange(row, 3).setValue("Done");
   }
   ```
   - This function runs **automatically** whenever a new row is inserted (e.g., via a Google Form, a mobile app, or a manual entry).  
   - Adjust the column indices if your layout differs.

4. **Set the trigger**  
   - In the Apps Script UI, click the clock icon (**Triggers**).  
   - Choose **Add Trigger**, select `onFormSubmit` as the function, and set the event source to **From spreadsheet → On form submit**.  
   - No time‑based schedule is needed; the trigger fires purely on the event.

5. **Test it**  
   - Add a new row manually or submit a test form.  
   - Verify that you receive the email and that the “Status” column changes to “Done”.  

6. **Optional: push to Slack**  
   - Create an Incoming Webhook in your Slack workspace (Settings → Apps → Incoming Webhooks).  
   - Copy the webhook URL.  
   - Extend the script:

   ```javascript
   var webhookUrl = "https://hooks.slack.com/services/XXXXX/XXXXX/XXXXX";
   var payload = {
     text: "New task: " + task
   };
