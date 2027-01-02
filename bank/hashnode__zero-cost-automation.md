# Zero-cost automation

# Zero‑Cost Automation

I spend my time finding ways to let simple scripts and free services handle repetitive chores without spending a dime. Below is the workflow I follow, with the exact tools, numbers, and steps that keep the process running reliably.

## 1. Spot the repetitive task  
I look for any action I perform more than once a week, such as:
- Adding a new row of data to a Google Sheet and needing a confirmation email.  
- Dropping a file into a specific Dropbox folder and wanting it automatically backed up to another cloud.  
- Receiving a form response in Typeform and creating a corresponding entry in a spreadsheet.

## 2. Choose a free tool  
I prefer tools that have a generous free tier or are completely open‑source:  

- **n8n (self‑hosted)** – runs on a modest VPS; the free tier allows 1,000 executions per month.  
- **IFTTT** – free plan supports three active applets, each with unlimited triggers.  
- **Google Apps Script** – completely free, runs inside Google Workspace; each script can execute for up to 90 minutes per day.  
- **Zapier** – free tier gives 100 tasks per month, which is enough for low‑volume personal automations.

## 3. Set up the trigger  
For each task I create a trigger that fires when the condition changes:  

- **Google Sheets**: use the “On form submit” trigger in Apps Script.  
- **Dropbox**: configure the “New file in folder” trigger in n8n, which checks the folder every 5 minutes.  
- **Typeform**: enable the “New response” webhook in IFTTT.

## 4. Define the action  
I write a short script or select a ready‑made action:  

- **Email**: in n8n, add an “Send Email” node; fill in the recipient, subject, and body using data from the trigger.  
- **Backup**: add a “Copy file” node that mirrors the new file to a secondary bucket.  
- **Spreadsheet entry**: use the “Create Spreadsheet Row” action in Zapier, mapping fields directly from the webhook payload.

## 5. Test with a sample  
I always run a single test case before enabling the full workflow:  
- Add a dummy row to the sheet, drop a test file, or submit a sample form.  
- Verify the email arrives, the backup completes, or the new row appears.  
- Check the execution logs; n8n shows each step’s duration, Apps Script displays runtime warnings, and IFTTT logs the event timestamp.

## 6. Deploy and monitor  
Once the test passes, I turn the workflow on. I monitor it by:  

- Reviewing the execution count in n8n’s dashboard (stays under the 1,000 limit).  
- Checking the “Task History” in Zapier to ensure no task is missed.  
- Looking at the Apps Script “Executions” sheet for any errors.

## 7. One honest limitation  
The free tiers impose hard caps: n8n stops executing new workflows after 1,000 runs per month, IFTTT disables additional applets once the three‑appelt limit is reached, and Google Apps Script enforces a daily execution time ceiling. When a task grows beyond these thresholds, I either upgrade to a paid plan or split the automation into multiple smaller flows.

## 8. Concrete numbers and tools recap  
- **n8n**: 1,000 executions/month, self‑hosted on a $5‑per‑month VPS.
