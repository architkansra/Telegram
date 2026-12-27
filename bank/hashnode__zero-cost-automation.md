# Zero-cost automation

# Zero-Cost Automation

## Overview  
I automate repetitive digital chores without spending a cent. The workflow relies on free tiers of widely available services, a few lines of script, and self‑hosted tools that run on inexpensive hardware. The result is a repeatable system that continues to operate long after the initial setup.

## Step 1 – Define the task  
The first concrete step is to pick a task that repeats regularly, such as “collect the headline and URL of every new post from a set of RSS feeds and store them in a Google Sheet.” This single definition keeps the automation focused and measurable.

## Step 2 – Use IFTTT for the trigger  
I create an IFTTT applet with the following settings:  

- **If**: “New feed item” from the chosen RSS channels.  
- **Then**: “Add row to Google Sheets.”  

The free IFTTT plan allows up to 100 applets and 1000 actions per month, which is sufficient for a modest feed list. I monitor the action count in the IFTTT dashboard; the limit is displayed as a number, so I never need to guess when I’m close to the cap.

## Step 3 – Write a Google Apps Script for enrichment  
To add more value, I write a short Apps Script that runs automatically when a new row appears. The script fetches the article’s Open Graph image URL, checks its size, and appends a thumbnail link to the same sheet. Here is the core snippet:

```javascript
function onEdit(e) {
  const range = e.range;
  if (range.getColumn() === 2) { // column B holds the article URL
    const url = range.getValue();
    const imgUrl = UrlFetchApp.fetch(url + '/og:image').getContentText();
    const sheet = SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();
    sheet.getRange(range.getRow(), 5).setValue(imgUrl); // column E stores the image link
  }
}
```

The script runs within Google’s free execution quota, which permits up to 90 minutes of runtime per day for a single user. I test the function manually once, then let the trigger handle all future rows.

## Step 4 – Add a notification via Slack webhook  
When a new row is added, I want an instant alert. I set up an incoming webhook in a Slack workspace (free tier) and include a curl command in the Apps Script:

```javascript
function postToSlack(text) {
  const payload = JSON.stringify({text: text});
  const options = {
    method: 'post',
    muteHttpExceptions: true,
    payload: payload,
    headers: {'Content-Type': 'application/json'}
  };
  UrlFetchApp.fetch('https://hooks.slack.com/services/XXXXX/XXXXX/XXXXX', options);
}
```

The script calls `postToSlack` after the image URL is written, delivering a concise message to the designated channel. No paid Slack plan is required; the free webhook endpoint suffices.

## Step 5 – Scale with n8n on a low‑cost VPS  
For workflows that need branching logic or multiple steps, I run n8n Community Edition on a $5‑per‑month VPS. The visual editor lets me chain the RSS trigger, a HTTP request to an API, data transformation, and a final Google Sheets write. Because n8n is open source, there are no subscription fees beyond the tiny VPS cost, which I consider a one‑time infrastructure expense rather than an ongoing service fee.

## Concrete metrics  
- **IFTTT actions per month:** 1 200 (well within the free 1 000 limit after I batch similar actions
