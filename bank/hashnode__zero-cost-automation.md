# Zero-cost automation

# How I Automated My Workflow for $0 (And Where It Actually Broke)

I run a small content pipeline that moves ideas from a notes app into published drafts, then notifies me when each one is ready for review. For a long time I paid for a Zapier plan to glue it together. Then I cancelled it and rebuilt the same flow using only free tiers and tools that cost nothing to run. The rebuilt version has been running for months without a bill. It is not as pretty as the paid one, but it does the job. Here is exactly how I built it, what it costs in real limits, and the one place it still bites me.

## The stack I ended up with

Nothing here requires a credit card:

- **Google Sheets** as the database. One tab called `ideas`, one called `published`.
- **Google Apps Script** as the logic layer. It runs on Google's servers, triggered by time or by sheet edits.
- **GitHub Actions** as the scheduler and runner for anything heavier than Apps Script can handle.
- **Make.com free tier** (1,000 operations per month) for the one integration I could not code cleanly myself.
- **A Slack incoming webhook** for notifications. Webhooks are free to create in any workspace you administer.

That is the whole system. No VPS, no container host, no subscription.

## Step 1: The sheet as the single source of truth

I kept the schema brutally simple so I never have to migrate it:

```
ideas tab
id | title | outline | status | created_by | notes
```

`status` moves through `draft`, `ready`, `published`, `archived`. Every automation reads and writes only that column plus `notes`. If I want to know where something is, I look at the sheet. There is no second dashboard.

## Step 2: Apps Script for the boring glue

Apps Script is the most underrated free automation tool I know. It ships with every Google account, has built-in triggers, and can send mail and hit HTTP endpoints.

I store the script in the sheet itself via Extensions > Apps Script. The core function looks like this:

```javascript
function notifyReady() {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('ideas');
  const rows = sheet.getDataRange().getValues();
  const header = rows[0];

  rows.slice(1).forEach((r, i) => {
    const status = r[header.indexOf('status')];
    const title = r[header.indexOf('title')];
    const notes = r[header.indexOf('notes')];

    if (status === 'ready' && !notes.includes('notified')) {
      UrlFetchApp.fetch('https://hooks.slack.com/services/XXX/YYY/ZZZ', {
        method: 'post',
        contentType: 'application/json',
        payload: JSON.stringify({ text: `Ready for review: ${title}` })
      });
      sheet.getRange(i + 2, header.indexOf('notes') + 1).setValue(notes + ' notified');
    }
  });
}
```

Then I add a time-driven trigger: every 15 minutes, run `notifyReady`. That is free. The quota that matters is UrlFetchApp, which allows 20,000 calls per day on a consumer account. I use maybe 40.

## Step 3: GitHub Actions for the heavy lifting

Apps Script is great for HTTP and sheet work, but it is bad at anything that needs a real runtime: parsing markdown, calling LLM APIs with retry logic, generating images. For that I use a scheduled GitHub Actions workflow in a private repo.

```yaml
name: draft-builder
on:
  schedule:
    - cron: '0 */4 * * *'
  workflow_dispatch:

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt
      - run: python build_drafts.py
        env:
          SHEET_ID: ${{ secrets.SHEET_ID }}
          SERVICE_ACCOUNT_JSON: ${{ secrets.SERVICE_ACCOUNT_JSON }}
```

The Python script reads rows with `status = draft`, does its work, writes the result back to the sheet, and flips the status to `ready`. Private repos get 2,000 free minutes per month. My job takes about 90 seconds per run, six times a day, which is roughly 270 minutes a month. Plenty of headroom.

The honest catch with GitHub Actions cron: scheduled workflows can be delayed by up to several minutes during peak load, and they are disabled automatically if the repo sees no activity for 60 days. I keep that in mind and push a trivial commit monthly if needed.

## Step 4: The one paid-feeling integration I could not code

One step in my pipeline requires converting a Notion page export into clean markdown with front matter. I tried writing a parser. It was fragile and ate a weekend. Instead I used Make.com's
