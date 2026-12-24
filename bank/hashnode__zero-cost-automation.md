# Zero-cost automation

# Building a Zero-Cost Automation Engine: How I Automated My Workflow Without Spending a Dime

For years, I thought automation meant paying for Zapier or Make.com. I was wrong. You can build a robust, reliable automation system that runs on free tiers of powerful tools, requiring zero monthly spend. I did it for my own content workflow, and it works.

Here is exactly how I built it, the tools I used, and the one trade-off you must accept.

## The Core Stack

I didn’t use a single paid subscription. Instead, I combined three free-tier services that talk to each other via APIs or simple triggers:

1.  **Google Sheets** as the database and trigger.
2.  **Google Apps Script** as the logic engine.
3.  **Telegram Bot** as the notification channel.

Yes, you can use email, but Telegram is faster, less cluttered, and the API is straightforward.

## Step 1: Set Up the Trigger in Google Sheets

I created a Google Sheet called "Content Pipeline." Column A is "Title," Column B is "Status," and Column C is "URL."

I added a simple script trigger: whenever a row is added or edited, run a function. This is free and unlimited for personal use.

## Step 2: Write the Apps Script

In Google Sheets, go to **Extensions > Apps Script**. Here’s the core logic:

```javascript
function onEdit(e) {
  var sheet = e.source.getActiveSheet();
  var range = e.range;
  var row = range.getRow();
  var value = e.value;

  // Only trigger when Status column (Column B) is updated
  if (range.getColumn() !== 2) return;
  if (row === 1) return; // Skip header

  var title = sheet.getRange(row, 1).getValue();
  var url = sheet.getRange(row, 3).getValue();

  if (value === "Published") {
    sendTelegramNotification(title, url);
  }
}

function sendTelegramNotification(title, url) {
  var botToken = "YOUR_BOT_TOKEN";
  var chatId = "YOUR_CHAT_ID";
  var message = "🚀 New Content Published:\n*Title:* " + title + "\n*URL:* " + url;

  var url = "https://api.telegram.org/bot" + botToken + "/sendMessage";
  var payload = {
    "chat_id": chatId,
    "text": message,
    "parse_mode": "Markdown"
  };

  UrlFetchApp.fetch(url, {
    method: "post",
    contentType: "application/json",
    payload: JSON.stringify(payload)
  });
}
```

This script checks if the status changes to "Published." If it does, it sends a formatted message to my Telegram bot.

## Step 3: Create a Telegram Bot

1. Open Telegram and search for `@BotFather`.
2. Send `/newbot` and follow the prompts.
3. Copy the API token.
4. Get your chat ID by sending a message to your bot and visiting `https://api.telegram.org/bot<YOUR_TOKEN>/getUpdates`. Look for `chat.id` in the response.

## Step 4: Connect and Test

Paste your bot token and chat ID into the script. Save and deploy. Now, when you change a row’s status to "Published" in Google Sheets, you get an instant Telegram notification.

## The Trade-Off: Manual Maintenance

The catch? You have to maintain the script. If Google changes its API, or if you need more complex logic (like posting to Twitter or LinkedIn), you’ll need to write more code. Zapier handles this for you, but it costs money. With Apps Script, you pay with your time.

For me, that’s a fair trade. I spend about 30 minutes a month tweaking the script. In return, I save hours of manual checking and get instant notifications.

## Why This Works for Evergreen Content

This automation isn’t tied to a trend or a specific year. It’s a simple trigger-action loop. Whether you’re publishing a blog post, a podcast episode, or a video, the logic remains the same. The tools are free, reliable, and widely used.

You don’t need to overcomplicate automation. Start small. Use what’s free. Scale when you need to.
