# Zero-cost automation

# Zero-Cost Automation: How I Run Scheduled Tasks Without Paying for a SaaS

I stopped paying for automation tools after my monthly bill hit $29 for a workflow that took 30 seconds to run. I rebuilt the same logic using free tiers and open-source tools, and it has run unattended for months.

The setup handles one specific job: every time a form submission arrives in my inbox, the script extracts the attachment, renames it with a timestamp, saves it to a folder, and appends a row to a tracking spreadsheet. Previously I did this by hand. Now it runs on a schedule without me touching it.

## The stack I use

I rely on three layers, all of which have permanent free tiers:

- **Google Apps Script** for the core logic and triggers
- **GitHub Actions** for scheduled execution when I need more control than a built-in trigger allows
- **Gmail and Google Sheets** as the data source and destination

No paid seats, no credit card required, and no usage-based billing that surprises me at the end of the month.

## Step 1: Write the automation in Google Apps Script

I open the script editor from a Google Sheet (Extensions > Apps Script) and write a function that does the actual work. Here is a simplified version of what I use:

```javascript
function processAttachments() {
  var threads = GmailApp.search('has:attachment subject:"Form Submission"');
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Log');
  
  threads.forEach(function(thread) {
    var messages = thread.getMessages();
    messages.forEach(function(message) {
      var attachments = message.getAttachments();
      attachments.forEach(function(attachment) {
        var file = DriveApp.createFile(attachment);
        var folder = DriveApp.getFolderById('FOLDER_ID_HERE');
        folder.addFile(file);
        DriveApp.getRootFolder().removeFile(file);
        
        var date = new Date();
        sheet.appendRow([
          message.getDate(),
          message.getFrom(),
          attachment.getName(),
          file.getUrl()
        ]);
      });
      message.markRead();
    });
  });
}
```

This searches for unread emails with attachments, saves each file to a specific Drive folder, logs the sender, filename, and link to the sheet, and marks the email as read so it is not processed twice.

## Step 2: Set the trigger

Inside the Apps Script editor, I click the clock icon (Triggers) and add a new trigger:

- Choose which function to run: `processAttachments`
- Select event source: Time-driven
- Type of time based trigger: Hour timer
- Select interval: Every 6 hours

That means the script wakes up four times a day, checks for new matching emails, and processes whatever it finds. I keep the volume low—usually under 40 files per week—so I never bump into execution limits.

## Step 3: Add a backup scheduler with GitHub Actions

Apps Script triggers are reliable for simple jobs, but I wanted a second layer for tasks that need to run on a strict calendar even if Google’s trigger service hiccups. I created a private repository, added a small Node.js script, and configured a workflow file:

```yaml
name: Nightly Export
on:
  schedule:
    - cron: '0 2 * * *'
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - run: node export.js
    env:
      SHEET_ID: ${{ secrets.SHEET_ID }}
      API_KEY: ${{ secrets.API_KEY }}
```

The `cron: '0 2 * * *'` line runs the job every night at 2:00 UTC. GitHub Actions
