# Zero-cost automation

# Zero‑Cost Automation

I have built a set of zero‑cost automations that run entirely on free services and open‑source software. Below is the exact workflow I use to sync email attachments, process them, and notify a team without paying a single cent.

## 1. Capture new email attachments
- **Tool:** Gmail + Google Apps Script (free tier)  
- **Steps:**  
  1. Open the script editor from the Gmail settings.  
  2. Paste the following code (the script runs on a 5‑minute trigger).  
  3. The script checks the inbox for unread messages, extracts the first attachment, and saves it to a designated Google Drive folder.

```javascript
function syncAttachments() {
  var threads = GmailApp.search('is:unread');
  threads.forEach(function(thread) {
    var msgs = thread.getMessages();
    msgs.forEach(function(msg) {
      var attachment = msg.getAttachments()[0];
      if (attachment) {
        var fileName = attachment.getName();
        var fileBlob = attachment.getBlob();
        DriveApp.createFile(fileName, fileBlob);
      }
    });
  });
}
```

## 2. Transform the file
- **Tool:** n8n (self‑hosted on a Raspberry Pi, free)  
- **Steps:**  
  1. Create a new workflow that triggers on a file‑added event in the Drive folder.  
  2. Add a “Google Drive” node to read the file, then a “Function” node that runs a simple Python script (hosted locally) to extract text.  
  3. The final node is a “Webhook” that posts the extracted text to a Slack channel.

## 3. Notify the team
- **Tool:** Slack (free tier)  
- **Steps:**  
  1. In the webhook URL, set the payload to include the extracted text and a link to the file in Drive.  
  2. Slack displays the message in the chosen channel instantly.

## 4. Monitor and maintain
- **Tool:** UptimeRobot (free for 50 monitors)  
- **Steps:**  
  1. Add a monitor for the n8n server URL to receive an alert if the service goes down.  
  2. Review the Google Apps Script execution log weekly; the free tier limits each run to 6 minutes, so large batches may need to be split across multiple triggers.

### Honest limitation
The biggest trade‑off is the execution‑time cap of Google Apps Script, which can slow down high‑volume automation runs. To mitigate this, I break the process into smaller chunks and use the free tier of n8n to handle the heavier lifting, accepting a modest increase in setup complexity for the cost savings.
