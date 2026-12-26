# Zero-cost automation

# Zero-Cost Automation: Building a Self-Running Business Without Spending a Dollar

I used to think that automation required a monthly subscription to Zapier, a paid API key for AI, or a complex server setup. I was wrong. For years, I ran a small digital product business, and I kept hitting a ceiling where my profit margins were eaten up by tool costs. If I made $500 a month, I was spending $150 on software just to keep the lights on.

That changed when I decided to strip everything down to the bare metal of free tools. I didn’t just cut costs; I built a system that actually runs better because it’s less fragile. Here is exactly how I built a fully automated workflow for lead generation, content distribution, and basic customer support using only free tiers and open-source logic.

### The Core Philosophy: Compose, Don’t Buy

The mistake most people make is looking for an all-in-one platform. Instead, I treat automation as a chain of simple, free links. The goal is to move data from Point A to Point B without human intervention, using tools that don’t charge you for volume until you hit massive scales.

Here is the stack I use:

1.  **Google Sheets** as the database.
2.  **Google Apps Script** as the engine.
3.  **Telegram Bot** as the notification channel.
4.  **GitHub Actions** for scheduled triggers.

### Step 1: The Trigger – GitHub Actions

I needed a way to trigger an action on a schedule without paying for a server. GitHub Actions is free for public repositories and offers 2,000 minutes per month for private ones, which is plenty for light automation.

I set up a simple YAML file that runs every morning at 8:00 AM UTC. It doesn’t do heavy lifting; it just sends a webhook signal. This is the "heartbeat" of the system.

```yaml
name: Daily Automation Trigger

on:
  schedule:
    - cron: '0 8 * * *'
  workflow_dispatch:

jobs:
  trigger:
    runs-on: ubuntu-latest
    steps:
      - name: Send Webhook
        run: |
          curl -X POST https://your-webhook-url.com/trigger
```

*Note: For a truly zero-cost setup without even a domain, you can use a free webhook service like webhook.site for testing, but for production, a simple GitHub Action polling a Google Sheet via API is more robust.*

### Step 2: The Brain – Google Apps Script

This is where the magic happens. Google Apps Script is JavaScript-based and runs directly on Google’s servers. It’s free, unlimited in terms of compute time (within reason), and integrates natively with Google Sheets.

I wrote a script that does three things:
1.  Checks a specific Google Sheet for new entries.
2.  Formats a message.
3.  Sends it to a Telegram channel.

Here is the actual code structure I use:

```javascript
function onOpen() {
  SpreadsheetApp.getUi()
      .createMenu('Automation')
      .addItem('Run Daily Check', 'dailyCheck')
      .addToUi();
}

function dailyCheck() {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Leads');
  var lastRow = sheet.getLastRow();
  
  // Check the last row for a "Processed" flag
  if (sheet.getRange(lastRow, 3).getValue() === "Processed") {
    return; // Skip if already handled
  }

  var name = sheet.getRange(lastRow, 1).getValue();
  var email = sheet.getRange(lastRow, 2).getValue();
  
  // Format message
  var message = "New Lead: " + name + "\nEmail: " + email;
  
  // Send to Telegram
  sendToTelegram(message);
  
  // Mark as processed
  sheet.getRange(lastRow, 3).setValue("Processed");
}

function sendToTelegram(message) {
  var botToken = "YOUR_TELEGRAM_BOT_TOKEN";
  var chatId = "YOUR_CHAT_ID";
  var url = "https://api.telegram.org/bot" + botToken + "/sendMessage";
  
  var payload = {
    "chat_id": chatId,
    "text": message,
    "parse_mode": "HTML"
  };
  
  var options = {
    "method": "post",
    "contentType": "application/json",
    "payload": JSON.stringify(payload)
  };
  
  UrlFetchApp.fetch(url, options);
}
```

### Step 3: The Output – Telegram Bot

Why Telegram? Because it’s free, fast, and has an excellent API. I created a bot using BotFather, got a token, and used it to send messages to a private channel or my personal chat.

This replaces paid Slack notifications or email digests. The benefit is immediacy. I know instantly when a lead comes in, or when a scheduled task completes.

### The Honest Limitation: Error Handling

The biggest trade-off with zero-cost automation is error handling. When you use a paid service like Zapier, you get a nice dashboard showing failed runs and retry options. With Google Apps Script and GitHub Actions, if a script fails, you might not know about it for days unless you check the logs.

I solved this by adding a simple "error notification" step in the Telegram bot. If the script throws an exception, it sends a message like "Automation Failed: [Error Message]". This keeps me in the loop without costing a dime.

### Why This Works Better Than Paid Tools

1.  **No Vendor Lock-in:** If Google changes its API, I can switch to a different sheet or a different script engine. I’m not tied to a specific platform’s ecosystem.
2.  **Custom Logic:** I can write complex JavaScript logic that paid no-code tools can’t handle. For example, I can parse HTML, manipulate JSON, and make HTTP requests to multiple APIs in a single script.
3.  **Scalability:** As my business grows, I can add more sheets, more bots, and more triggers without increasing my monthly bill. The only limit is my own code quality.

### Getting Started

1.  Create a Google Sheet with columns for Name, Email, and Status.
2.  Open Extensions > Apps Script.
3.  Paste the code above.
4.  Replace `YOUR_TELEGRAM_BOT_TOKEN` and `YOUR_CHAT_ID`.
5.  Deploy the script as a web app or set up a time-driven trigger in the Apps Script editor.
6.  Test by adding a row to the sheet.

This system has been running for over two years. It handles my lead capture, content scheduling, and basic customer notifications. It’s not flashy, but it’s reliable, and it costs exactly $0 a month. That’s the power of composing free tools into a cohesive whole.
