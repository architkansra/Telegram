# Zero-cost automation

# Zero-Cost Automation: My $0 Online-Earning Stack

I stopped paying for automation tools after my first $47 invoice. At the time, I was running a small side project that monitored freelance job boards and sent me leads. The tool I was using charged by the task, and my bill climbed faster than my earnings. I rebuilt the entire pipeline using only free services, and it has run for months without charging me a cent.

Here is exactly how I built it, what it costs, and where it breaks.

## The Zero-Cost Stack

I use five tools. None require a credit card to start, and the free tiers handle my actual volume without upgrades.

- **Google Apps Script** — runs scheduled jobs and fetches web data. Free with any Google account.
- **Google Sheets** — acts as my lightweight database and lead log. Free.
- **Telegram Bot API** — sends instant alerts to my phone. Free.
- **Make.com** — connects apps when I need multi-step logic. Free tier allows 1,000 operations per month.
- **GitHub Actions** — runs code on a schedule for more complex scrapers. Free tier includes 2,000 minutes per month for public repositories.

I do not pay for proxies, CAPTCHA solvers, or hosted servers. I keep the logic simple enough that public endpoints and free quotas cover everything.

## The Workflow: Job-Lead Monitor

My most-used automation watches a freelance job board’s RSS feed, filters for specific keywords, logs matches to a spreadsheet, and pings me on Telegram. It runs every 15 minutes and costs $0 per month.

### Step 1: Set up the spreadsheet

Create a Google Sheet with these column headers in row one:

| Source | Title | Link | Keyword Matched | Status |
|--------|-------|------|-----------------|--------|

I add one row per lead. The Status column starts as "New" and I manually change it to "Applied" or "Ignored" later.

### Step 2: Create the bot

In Telegram, message @BotFather and run `/newbot`. Choose a name and username. BotFather returns an API token. Save it.

Message your new bot once so it has a chat ID. To find the chat ID, open this URL in a browser, replacing `YOUR_TOKEN` with the token from BotFather:

```
https://api.telegram.org/botYOUR_TOKEN/getUpdates
```

Look for `"chat":{"id":123456789}`. That number is your chat ID. Save it.

### Step 3: Write the Google Apps Script

Open your Google Sheet, click Extensions > Apps Script, and paste this code. Replace `YOUR_TELEGRAM_TOKEN`, `YOUR_CHAT_ID`, and `YOUR_RSS_URL` with your values.

```javascript
function checkJobs() {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();
  var url = "YOUR_RSS_URL";
  var xml = UrlFetchApp.fetch(url).getContentText();
  var document = XmlService.parse(xml);
  var root = document.getRootElement();
  var items = root.getChildren("channel")[0].getChildren("item");
  
  var keywords = ["python", "automation", "javascript", "react"];
  var token = "YOUR_TELEGRAM_TOKEN";
  var chatId = "YOUR_CHAT_ID";
  
  for (var i = 0; i < items.length; i++) {
    var title = items[i].getChild("title").getText();
    var link = items[i].getChild("link").getText();
    var lowerTitle = title.toLowerCase();
    
    for (var k
