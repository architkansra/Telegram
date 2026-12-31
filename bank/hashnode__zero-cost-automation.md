# Zero-cost automation

# Zero‑Cost Automation: Build Powerful Workflows Without Spending a Dime  

I spent countless evenings wrestling with repetitive chores—copy‑pasting data, sending the same reminder email, cleaning up stale files. The budget was tight, so I turned to the universe of free tools, APIs, and platform‑level “no‑cost” tiers. What follows is a practical, step‑by‑step guide that shows how you can replicate the same results without opening your wallet.

---

## 1. Pinpoint the Tasks Worth Automating  

Before you dive into any tool, list the actions that consume at least **15 minutes** of manual effort each week. Use a simple table to capture:

| # | Task | Frequency | Pain Point |
|---|------|-----------|------------|
| 1 | Export sales data from a spreadsheet and email it | Daily | Manual copy‑paste |
| 2 | Post a Slack reminder for stand‑up | Weekdays | Forgetting to send |
| 3 | Delete Git branches older than 30 days | Weekly | Clutter in repo |
| 4 | Sync new form submissions to a Notion database | Real‑time | Duplicate entry work |
| 5 | Archive completed Trello cards to Google Drive | Daily | Scattered records |

Pick one task to prototype; the same patterns will apply to the rest.

---

## 2. Free Automation Platforms You Can Leverage  

| Platform | Free Tier Highlights | Typical Use‑Case |
|----------|----------------------|------------------|
| **Google Apps Script** | Unlimited executions for personal Google accounts, runs as a simple web app or time‑triggered script | Manipulating Sheets, Docs, Gmail, Calendar |
| **GitHub Actions** | 2 000 minutes of runner time per month, unlimited public workflows | Scheduled scripts, CI‑style automation |
| **Zapier (Free)** | 5 single‑step Zaps, 100 tasks/mo | Quick integrations between popular SaaS |
| **IFTTT (Free)** | Unlimited applets, limited to single triggers/actions | Simple “if this then that” automations |
| **n8n (Self‑hosted)** | Open‑source, can run on free tier of Railway/Render (≈ 500 MB RAM) | Complex multi‑step workflows |
| **Cloudflare Workers** | 100 000 requests/day, 30 ms CPU time per request | Edge‑level transformations, webhook handling |
| **AWS Lambda (Free Tier)** | 1 000 000 requests/mo + 400 000 GB‑seconds compute | Serverless functions with API Gateway |
| **Microsoft Power Automate (Free)** | 15‑flow limit, basic connectors | Office 365 ecosystem automations |

All of these services are usable without a credit card, provided you stay within the listed limits.

---

## 3. Hands‑On Example: Daily Google Sheet → Slack Summary  

**Goal:** Every weekday at 09:00 AM, extract rows added in the last 24 hours from a Google Sheet and post a formatted message to a Slack channel.

### 3.1 Prerequisites  

1. **Google Sheet** with column headers (`Timestamp`, `Name`, `Value`).  
2. **Slack Incoming Webhook URL** (create a webhook in the channel’s “Integrations” settings).  
3. A Google account with edit access to the sheet.

### 3.2 Create the Apps Script  

1. Open the sheet → **Extensions → Apps Script**.  
2. Replace the default code with the snippet below.

```javascript
// ==== CONFIGURATION ====
const SHEET_ID = 'YOUR_SHEET_ID';               // copy from the URL
const SLACK_WEBHOOK = 'https://hooks.slack.com/services/XXX/YYY/ZZZ';
const TIMEZONE = 'America/New_York';            // adjust to your locale
// =======================

function postDailySummary() {
  const ss = SpreadsheetApp.openById(SHEET_ID);
  const sheet = ss.getSheetByName('Sheet1');   // adjust if needed
  const now = new Date();
  const yesterday = new Date(now.getTime() - 24 * 60 * 60 * 1000);
  
  // Pull rows where Timestamp >= yesterday
  const rows = sheet.getDataRange().getValues();
  const header = rows.shift();                 // first row is header
  const tsIdx = header.indexOf('Timestamp');
  const nameIdx = header.indexOf('Name');
  const valueIdx = header.indexOf('Value');

  const filtered = rows.filter(r => {
    const ts = new Date(r[tsIdx]);
    return ts >= yesterday && ts <= now;
  });

  if (filtered.length === 0) {
    Logger.log('No new rows today.');
    return;
  }

  // Build Slack message
  let text = '*Daily Summary*\n';
  filtered.forEach(r => {
    const time = Utilities.formatDate(new Date(r[tsIdx]), TIMEZONE, 'HH:mm');
    text += `• ${time} – ${r[nameIdx]}: ${r[valueIdx]}\n`;
  });

  // Send to Slack
  const payload = {
    text: text,
    mrkdwn: true
  };
  const options = {
    method: 'post',
    contentType: 'application/json',
    payload: JSON.stringify(payload)
  };
  UrlFetchApp.fetch(SLACK_WEBHOOK, options);
}
```

3. **Replace
