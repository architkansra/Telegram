# Zero-cost automation

# Zero-Cost Automation

I’ve built a reliable zero‑cost automation pipeline using only free tools and open‑source scripts. Below is the exact setup I use, with concrete numbers, tools, and steps that work regardless of when you read this.

## The Core Stack

| Component | Free Service / Tool | What It Does | Concrete Figure |
|-----------|--------------------|--------------|-----------------|
| Trigger   | GitHub Actions (free tier) | Starts the workflow on a schedule or event | 1 run per trigger |
| Scripting | Google Apps Script (free with a Google account) | Writes and runs JavaScript that interacts with Google Sheets, Gmail, etc. | Unlimited executions within quota |
| Data Store| Google Sheets (free) | Holds the data that the automation manipulates | Up to 5 million cells per spreadsheet |
| Notification| Telegram Bot API (free) | Sends a message when a step finishes | Unlimited messages per day |
| Optional  | Python on Replit (free tier) | Runs a small Python script for data processing | 1 GB storage, 500 MB RAM per container |

## Step‑by‑Step Implementation

1. **Define the repetitive task**  
   I needed to pull daily sales numbers from a CSV file stored in a Google Drive folder and write the totals into a Google Sheet.

2. **Create a GitHub Action trigger**  
   - In the repository, add a file `.github/workflows/daily.yml`.  
   - Use the `schedule` event with a cron expression that fires once every 24 hours.  
   - The free tier allows one concurrent run, which is enough for my single‑file process.

3. **Write the processing script**  
   - Open Google Apps Script from the sheet menu.  
   - Paste the following code (adjusted for my folder ID and sheet name):  

   ```javascript
   function runDailyAutomation() {
     const folderId = 'YOUR_FOLDER_ID';
     const sheetName = 'Sheet1';
     const fileIter = DriveApp.getFolderById(folderId).getFiles();
     while (fileIter.hasNext()) {
       const file = fileIter.next();
       if (file.getName().endsWith('.csv')) {
         const csvData = Utilities.parseCsv(file.getBlob().getDataAsString());
         const sheet = SpreadsheetApp.getActive().getSheetByName(sheetName);
         const total = csvData.reduce((sum, row) => sum + parseFloat(row[1]), 0);
         sheet.appendRow([new Date(), total]);
       }
     }
   }
   ```

   - Save the script. The free quota permits up to 90 minutes of execution time per day, more than enough for a few hundred rows.

4. **Add a notification step**  
   - In the same GitHub Action workflow, after the script finishes, use a curl command to call the Telegram Bot API:  

   ```yaml
   - name: Send completion message
     run: |
       curl -s "https://api.telegram.org/botYOUR_BOT_TOKEN/sendMessage?chat_id=YOUR_CHAT_ID&text=Daily automation finished"
   ```

5. **Test the whole pipeline**  
   - Manually trigger the workflow from the GitHub UI.  
   - Verify that a new row appears in the sheet and that the Telegram message arrives.  

6. **Monitor usage**  
   - GitHub Actions shows the number of minutes used each month.  
   - Google Apps Script displays execution count and runtime limits.  

## One Honest Limitation

The free tier of GitHub Actions caps the total number of minutes per month (currently 2
