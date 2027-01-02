# Zero-cost automation

# Zero-Cost Automation: How I Built a Working Pipeline for $0/Month

I run a small operation with no automation budget, so every tool in this pipeline had to be free at the point of use. The result is not elegant, but it has run for long stretches without a subscription: Gmail catches the work, Google Sheets stores it, Google Apps Script moves it, and a Telegram bot reports it.

## What I automated

I wanted a follow-up tracker. Whenever an email lands in a Gmail label called `@followup`, a row should appear in a Google Sheet. Once a week, I get a Telegram message listing anything still marked open.

No CRM. No paid connector. No webhook service with a monthly fee.

## The stack

- **Gmail** for intake and labeling
- **Google Sheets** for storage
- **Google Apps Script** for logic and triggers
- **Telegram Bot API** for notifications
- **Google Drive** for hosting the script project

Cash cost: $0. The cost is quota, complexity, and maintenance time.

## Step 1: Create the label and sheet

In Gmail, create a label named `@followup`. In Google Sheets, create a tab named `Followups` with these columns:

1. Received date  
2. Sender  
3. Subject  
4. Status  
5. Gmail message ID  

The message ID is important. It prevents duplicate rows when the same thread is processed more than once.

## Step 2: Add the Apps Script

Open the sheet, then go to **Extensions → Apps Script**. Replace the default code with this:

```javascript
const SHEET_ID = 'YOUR_SHEET_ID';
const BOT_TOKEN = 'YOUR_TELEGRAM_BOT_TOKEN';
const CHAT_ID = 'YOUR_TELEGRAM_CHAT_ID';

function syncFollowups() {
  const label = GmailApp.getUserLabelByName('@followup');
  if (!label) return;

  const threads = label.getThreads(0, 25);
  const sheet = SpreadsheetApp.openById(SHEET_ID).getSheetByName('Followups');

  const lastRow = sheet.getLastRow();
  const existingIds
