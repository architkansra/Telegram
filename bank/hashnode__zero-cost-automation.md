# Zero-cost automation

# The $0 Automation Stack That Actually Ran My Freelance Lead Pipeline

I spent a long time assuming "free automation" meant a Zapier free tier that choked after 100 tasks. It doesn't have to. The stack below cost me exactly zero dollars in subscriptions and handled lead capture, deduplication, routing, and a weekly digest for a long stretch. It is not pretty. It is reliable enough that I stopped thinking about it.

## The problem I was solving

Leads arrived from three places: a contact form, a referral email thread, and a community Slack. I was copying them into a spreadsheet by hand, then forgetting to follow up. The follow-ups were the real leak. I needed capture, dedup, and a reminder loop. Budget: nothing.

## The stack

- **Tally** (free plan) for the contact form. Unlimited submissions, webhook support on the free tier. I used it because Google Forms webhooks are awkward.
- **Google Sheets** as the database. One tab: `Leads` with columns `ReceivedAt`, `Source`, `Name`, `Email`, `Budget`, `Status`, `Notes`.
- **Google Apps Script** attached to that sheet. This is the whole engine. Free, runs on Google's infra, no server to maintain.
- **Gmail** as the notification channel via `MailApp`.
- **Make.com free tier** for one job only: parsing referral emails and pushing them to the sheet. 1,000 operations per month was plenty for my volume.

That's it. No Zapier, no paid n8n cloud, no VPS.

## Step 1: The capture webhook

In Apps Script, I deployed a web app with `doPost`. Tally sends a JSON payload on every submission. The handler validates a shared secret in the query string, extracts fields, and appends a row.

```javascript
function doPost(e) {
  if (e.parameter.secret !== PropertiesService.getScriptProperties().getProperty('SECRET')) {
    return ContentService.createTextOutput('unauthorized');
  }
  const payload = JSON.parse(e.postData.contents);
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Leads');
  sheet.appendRow([
    new Date(),
    'form',
    payload.data.fields.find(f => f.key === 'name')?.value || '',
    payload.data.fields.find(f => f.key === 'email')?.value || '',
    payload.data.fields.find(f => f.key === 'budget')?.value || '',
    'new',
    ''
  ]);
  return ContentService.createTextOutput('ok');
}
```

The secret lives in Script Properties, not in the code. Small thing, but it keeps the webhook from being spammed by crawlers.

## Step 2: Deduplication

Before appending, I check whether the email already exists in column D. If it does, I append a row marked `duplicate` instead of `new` and skip notifications. Duplicates still get logged so I can see repeat interest, which is itself a signal.

```javascript
function isDuplicate(email) {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Leads');
  const values = sheet
