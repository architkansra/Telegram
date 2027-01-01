# Zero-cost automation

# Building Zero-Cost Automations That Actually Run

I stopped paying for automation when my monthly bill hit $47 for a workflow that ran twice a week. The tasks were simple: move an email attachment, rename it, and post a message to a team chat. I was paying a subscription for something a free script could do overnight. That was the moment I rebuilt my stack with tools that charge nothing, and I have not looked back.

Zero-cost automation means the software is free and the infrastructure costs nothing to operate. It does not mean "free trial" or "free forever until you hit ten tasks." I only use services with a permanent free tier or self-hosted options that run on hardware I already own.

My core stack consists of four pieces:

- **Google Apps Script** for triggers and Gmail/Drive actions. It runs on Google's servers, requires no credit card, and costs nothing for personal accounts.
- **n8n** self-hosted via Docker for visual workflows that connect more than two apps. The software is free; you supply the computer.
- **GitHub Actions** for scheduled checks and repository-based tasks. The free tier includes enough monthly minutes for personal automations.
- **Telegram Bot API** for notifications. Creating a bot through BotFather is free, and messaging yourself is free.

Here is one automation I run myself. It watches a Gmail label called `Invoices`, saves any attachment to Google Drive, logs the filename in a Sheet, and sends me a Telegram alert.

### Step 1: Label the mail
In Gmail, create a filter that applies the label `Invoices` to messages from your vendors or containing the word "invoice." Test it manually with one email first.

### Step 2: Create the script
Go to `script.new`, create a new project, and paste this code:

```javascript
function processInvoices() {
  var label = GmailApp.getUserLabelByName('Invoices');
  var threads = label.getThreads();
  var folder = DriveApp.getFolderById('YOUR_DRIVE_FOLDER_ID');
  var sheet = SpreadsheetApp.openById('YOUR_SHEET_ID').getSheets()[0];

  for (var i = 0; i < threads.length; i++) {
    var messages = threads[i].getMessages();
    for (var j = 0; j < messages.length; j++) {
      var attachments = messages[j].getAttachments();
      for (var k = 0; k < attachments.length; k++) {
        var file = attachments[k];
        folder.createFile(file);
        sheet.appendRow([new Date(), messages[j].getFrom(), file.getName()]);
        sendTelegram('Saved: ' + file.getName());
      }
    }
    label.removeFromThread(threads[i]);
  }
}

function sendTelegram(text) {
  var token = 'YOUR_BOT_TOKEN';
  var chatId = 'YOUR_CHAT_ID';
  var url = 'https://api.telegram.org/bot' + token + '/sendMessage?chat_id=' + chatId + '&text=' + encodeURIComponent(text);
  UrlFetchApp.fetch(url);
}
```

Replace `YOUR_DRIVE_FOLDER_ID` with the ID from your Drive folder URL, `YOUR_SHEET_ID` with the ID from your Google Sheet URL, and insert your Telegram bot token and chat ID.

### Step 3: Get a Telegram bot
Message BotFather on Telegram, run `/newbot`, and save the API token. Then message your new bot once and visit `https://api.telegram.org/bot<TOKEN>/getUpdates` in a browser to find your chat ID in the JSON response.

### Step 4: Schedule it
In the Apps Script editor, click Triggers (clock icon), add a new
