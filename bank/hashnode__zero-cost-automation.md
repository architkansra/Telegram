# Zero-cost automation

# Zero‑Cost Automation

I have built a system that moves data between services without paying for any software. The following steps describe the exact tools, numbers, and actions I used, so you can replicate the workflow yourself.

## Define the workflow

- Identify a source that produces new items for free, such as an RSS feed, a Gmail label, or a Google Form.
- Choose a destination where the data will be stored or acted upon, for example a Google Sheet, a Discord channel, or a Slack workspace.
- Decide on the action to take when a new item appears: add a row, send a message, or trigger another API call.

## Set up the trigger with IFTTT

1. Create a free IFTTT account.
2. Add a new applet.
3. Choose “RSS Feed” as the trigger service and select “New feed item” as the trigger event.
4. Enter the URL of the RSS feed you want to monitor (for example, `https://example.com/rss`).
5. Choose “Webhooks” as the action service.
6. Select “Receive a web request” and give the event a short name, such as `new_item`.
7. Save the applet.

## Write the Google Apps Script

1. Open Google Drive, click “New → Google Apps Script.”
2. In the script editor, add the following code:

```javascript
function receiveNewItem(event) {
  var payload = JSON.parse(event.parameter.payload);
  var title = payload.title;
  var link = payload.url;
  var sheet = SpreadsheetApp.openById('YOUR_SHEET_ID').getSheetByName('Items');
  sheet.appendRow([new Date(), title, link]);
}
```

3. Replace `YOUR_SHEET_ID` with the ID of the Google Sheet you created for this automation.
4. Click “Deploy → New deployment,” choose “Web app,” set “Execute as” to “Me,” and “Who has access” to “Anyone, even anonymous.”
5. Copy the generated URL; this is the webhook endpoint that IFTTT will call.

## Connect IFTTT to the script

1. In the IFTTT applet editor, set the webhook request body to `payload={{Value1}}` and `payload={{Value2}}` (the actual fields will be filled automatically).
2. In the “Add filter code” section, paste:

```javascript
if (payload.title && payload.url) {
  // proceed
}
```

3. Save the applet. Now every new RSS item will trigger the script, which appends a row to the sheet.

## Add a processing step

1. In the same Apps Script project, create a second function that runs on a time‑driven trigger (for example, every 6 hours).

```javascript
function postDailySummary() {
  var sheet = SpreadsheetApp.openById('YOUR_SHEET_ID').getSheetByName('Items');
  var data = sheet.getDataRange().getValues();
  var lastRow = data[data.length - 1];
  var title = lastRow[1];
  var link = lastRow[2];
  var message = "New article: " + title + " – " + link;
  
  var webhookUrl = "YOUR_DISCORD_WEBHOOK_URL";
  var options = {
    method: "post",
    payload: JSON.stringify({content: message})
  };
  UrlFetchApp.fetch(webhookUrl, options);
}
```

2. Replace `YOUR_DISCORD_WEBHOOK_URL` with the URL you obtain from Discord’s webhook creation page.
3. In the Apps Script UI, set a trigger for `postDailySummary` to run every 6 hours (or any interval you prefer).
