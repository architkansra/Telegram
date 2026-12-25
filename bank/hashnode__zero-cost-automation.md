# Zero-cost automation

# Zero‑Cost Automation

I’ve built a reliable zero‑cost automation pipeline that runs without any subscription fees. The system uses free services, open‑source tools, and a handful of scripts to move data, trigger actions, and keep my workflow humming. Below is the exact setup I use, with concrete numbers, tools, and steps that you can replicate.

## Step 1: Identify the trigger

The first thing I decide is what event should start the automation. Common free triggers include:

* **New email in Gmail** – I create a filter that labels messages from a specific address.
* **New RSS item** – I subscribe to a feed and let the service watch for new entries.
* **File added to a folder** – I use Google Drive’s “new file” trigger.

For this example, I watch for **new emails** that contain the word “invoice”. The Gmail filter adds the label “Invoice‑Pending”, which becomes the automation’s trigger.

## Step 2: Choose a free automation platform

I rely on two complementary free services:

1. **Google Apps Script** – a built‑in JavaScript environment that runs inside my Google account. It offers unlimited executions for simple tasks and costs nothing beyond my Google storage quota.
2. **IFTTT (Free tier)** – provides a visual interface for linking services. The free plan allows **100 applets** and **15 minutes of daily active time**, which is more than enough for low‑volume personal automation.

I keep the Apps Script for heavy lifting (e.g., parsing PDFs) and use IFTTT for quick, low‑volume connections (e.g., sending a Slack message).

## Step 3: Build the workflow

### 3.1. Parse the email (Apps Script)

```javascript
function parseInvoice(e) {
  var thread = e.subject; // Gmail passes the thread ID
  var messages = GmailApp.getThreadById(thread).getMessages();
  var body = messages[0].getPlainBody();

  // Extract the PDF attachment link (example)
  var match = body.match(/https:\/\/drive\.google\.com\/drive\/files\/(\w+)/);
  if (match) {
    var fileId = match[1];
    var file = DriveApp.getFileById(fileId);
    var pdfBlob = file.getBlob().getDataAsString('application/pdf');
    // Save PDF to a designated folder
    var folder = DriveApp.getFolderById('YOUR_FOLDER_ID');
    folder.createFile(pdfBlob);
    return 'PDF saved';
  }
  return 'No attachment found';
}
```

* **Execution limits:** The script runs for up to **6 minutes** per execution and can process **~20 emails** in a single run, which is sufficient for my daily load.
* **Cost:** Zero – only my Google storage is used.

### 3.2. Notify via Slack (IFTTT)

1. Create an IFTTT applet: **If** “New email with label Invoice‑Pending” **then** “Send a message to Slack”.
2. Map the email subject to the Slack channel. The free tier allows **15 minutes of active time per day**, which translates to roughly **150 notifications** – more than enough for my needs.

## Step 4: Test and monitor

I run the Apps Script manually once to verify that the PDF is saved correctly. After that, I let the Gmail filter fire automatically. To monitor:

* **Apps Script logs** – I add `Logger.log()` statements and view them in the script editor. Each run shows the number of emails processed.
* **IFTTT activity dashboard** – displays the count of triggered applets per day.

If the log shows “No
