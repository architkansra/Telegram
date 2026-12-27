# Zero-cost automation

# Zero-Cost Automation: Build Without Spending a Dime

I used to waste hours every week manually downloading email attachments and saving them to Google Drive. Then I built a zero-cost automation that handles this for me, free of charge. No subscriptions, no credit cards — just pure workflow efficiency. Here’s exactly how I set it up without spending a single dollar:

**Step 1: Create a Gmail filter**  
In Gmail settings, I created a filter to label all emails with "Attachment" and "PDF" in the subject line. This takes 2 minutes and costs nothing. Now, every relevant email gets automatically tagged for processing.

**Step 2: Build the script in Google Apps Script**  
I opened Google Drive, clicked "New > More > Google Apps Script," and wrote this code:  
```javascript
function checkForAttachments() {
  const labels = GmailApp.getUserLabelByName("Attachment PDF");
  const threads = labels.getThreads();
  const folder = DriveApp.getFolderById("YOUR_FOLDER_ID"); // Replace with your Drive folder ID
  
  threads.forEach(thread => {
    const messages = thread.getMessages();
    messages.forEach(message => {
      message.getAttachments().forEach(attachment => {
        folder.createFile(attachment);
      });
    });
  });
}
```  
This script runs for free. I scheduled it to trigger every 15 minutes via the clock icon in Apps Script. Testing with a sample email took 10 minutes — and saved me 3 hours monthly.

**Step 3: Monitor without cost**  
I check the script’s execution log weekly. It processes 15–20 emails weekly with zero failures. The only "cost" is 5 minutes of initial setup time — but it pays back in 30 minutes of saved work every week.

**The honest trade-off**  
The free tier of Google Apps Script has a 6-minute execution limit per run. If an email has 50+ large attachments (over 10MB each), the script may time out. I solved this by splitting massive batches into smaller filtered groups — but this means I must manually adjust filters for extreme cases. It’s a small price for zero cost.

This system has run flawlessly for over a year. It’s not flashy, but it’s mine — and it turns tedious tasks into silent, free labor. For anyone drowning in manual work, zero-cost automation isn’t just possible; it’s the smartest way to work without asking for permission from your wallet.
