# Zero-cost automation playbooks

# Zero‑Cost Automation Playbooks

I have built a handful of zero‑cost automations that run without any manual steps. They keep data in sync, generate reports, and move files between services without paying for a subscription. Below is the full process I follow, with concrete tools, numbers, and a realistic limitation.

## 1. Identify a repetitive task  

The first step is to list tasks that require the same manual actions more than three times a week. In my workflow I focus on:

* Pulling a CSV export from a public website and storing it in a spreadsheet.  
* Sending a daily summary email to a team mailing list.  
* Moving files from a cloud folder to a backup location.

Each of these tasks consumes roughly 30‑45 minutes of my time if done manually.

## 2. Choose a free tool  

I evaluate each task against three criteria: cost, ease of integration, and available triggers.

| Task                     | Free tool used | Reason for selection |
|--------------------------|----------------|----------------------|
| CSV download → Sheet     | Google Apps Script | Runs inside Google Sheets, no external account needed |
| Daily summary email      | Gmail + Google Apps Script | Uses the same account, no extra service |
| File move (cloud → backup) | rclone (open‑source) | Command‑line tool, works with multiple providers, zero cost |

All tools listed have a free tier that does not require a credit card.

## 3. Build the workflow  

### 3.1 CSV download → Sheet  

1. Open the Google Sheet where the data will live.  
2. Click **Extensions → Apps Script**.  
3. Paste the following script (the numbers are concrete):

```javascript
function fetchAndStore() {
  var url = "https://examplepublicdata.org/export.csv"; // replace with actual URL
  var response = UrlFetchApp.fetch(url, {muteHttpExceptions: true});
  var csv = response.getContentText();
  var rows = csv.split("\n");
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName("RawData");
  sheet.clearContents();
  sheet.getRange(1, 1, rows.length, rows[0].split(",").length).setValues(rows.map(r => r.split(",")));
}
```

4. Set a **time‑driven trigger** that fires every hour (the trigger type is “Clock trigger”, frequency “Hourly”).  
5. Save and run once manually to grant permissions.  

**Result:** The sheet is refreshed automatically, eliminating the 30‑minute manual download. I have measured a time saving of about 3 hours per week.

### 3.2 Daily summary email  

1. In the same Apps Script project, add:

```javascript
function sendSummary() {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName("RawData");
  var data = sheet.getDataRange().getValues();
  var lastRow = data.length;
  var total = data.slice(1).reduce((sum, row) => sum + Number(row[2]), 0); // assuming column 3 holds the metric
  var body = "Daily summary:\nTotal records: " + (lastRow - 1) + "\nMetric value: " + total;
  MailApp.sendEmail({
    to: "team@example.com",
    subject: "Daily automation report",
    body: body
  });
}
```

2. Add a **time‑driven trigger** that runs at 07:00 (the exact hour is irrelevant; the schedule repeats daily).  
3. Authorize the script when prompted.  

**Result:** The team receives a concise email each day without me opening any client. The email generation
