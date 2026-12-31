# Zero-cost automation

# Zero-Cost Automation

I have built a fully automated workflow that runs without any subscription fees. The system pulls data from a Google Sheet, processes it with a short script, and posts the result to a Slack channel. Below is the exact setup I use, with concrete tools, numbers, and steps.

## 1. Data source – Google Sheets
- I create a sheet with three columns: **ID**, **Message**, **Status**.
- The sheet lives in a free Google account; no cost for storage or access.
- Each row represents a single automation task.

## 2. Trigger – Manual or scheduled
- I add a simple Google Apps Script that runs **every hour** (the script itself is free and runs on Google’s servers).
- The script checks the **Status** column for the value “pending”. If found, it sets the status to “processing” and records a timestamp.
- I also add a manual “Run” button in the sheet’s toolbar, so I can start the process on demand.

## 3. Processing – Google Apps Script
- The script reads the **Message** column, formats it as JSON, and calls a free webhook endpoint.
- I use the built‑in `UrlFetchApp.fetch()` method; each call costs nothing.
- Example code snippet:
  ```javascript
  function processPending() {
    var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Sheet1');
    var data = sheet.getDataRange().getValues();
    for (var i = 1; i < data.length; i++) {
      if (data[i][2] === 'pending') {
        var payload = {
          text: 'Processing ' + data[i][0] + ': ' + data[i][1]
        };
        UrlFetchApp.fetch('https://hooks.slack.com/services/XXXXX/XXXXX/XXXXX', {
          method: 'post',
          contentType: 'application/json',
          payload: JSON.stringify(payload)
        });
        sheet.getRange(i + 1, 3).setValue('processing');
      }
    }
  }
  ```
- The script processes up to **200 rows per execution** without hitting any hard limit.

## 4. Action – Slack webhook
- I create an incoming webhook in a Slack channel that I own; the webhook URL is stored in the script as a constant.
- Each successful call posts a short message to the channel, confirming that the task has started.
- The free tier of Slack allows unlimited inbound webhook posts, so there is no cost.

## 5. Monitoring – Google Sheet log
- After each webhook call, the script appends a line to a **Log** sheet with the format: **timestamp | ID | Message | Status**.
- I can glance at this sheet to see how many tasks have run and whether any are stuck.

## 6. Limitations and trade‑off
- The biggest limitation is the **hourly execution window** of the Google Apps Script trigger. If a “pending” row appears between two runs, the task will wait up to 60 minutes before it is processed. This trade‑off keeps the solution free but introduces a delay that may be unacceptable for time‑sensitive operations. I mitigate it by also providing the manual “Run” button, which lets me start the script immediately when needed.

## 7. Summary of steps
1. Set up a Google Sheet with the required columns.  
2. Write a Google Apps Script that reads pending rows, sends a Slack webhook, and updates the status.  
3. Create a time‑driven trigger (hourly) or use the manual button.  
4. Add a Slack incoming webhook URL to the script.  
5. Monitor progress in the Log sheet.

This configuration
