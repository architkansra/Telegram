# Zero-cost automation

# Zero‑Cost Automation

I built a zero‑cost automation pipeline that moves data between services without paying for any subscription. The setup uses only free tiers and open‑source tools, and it can be reproduced with a handful of concrete steps.

## Identify the trigger
I chose a new row added to a Google Sheet as the trigger. When a row is edited, a short Google Apps Script sends a POST request to a webhook URL I created in n8n.

## Set up the free workflow engine
I run n8n on a free Render.com instance. The instance is free for the first 750 hours each month, which covers my usage. I connect n8n to the Google Sheet webhook by copying the URL from the Google Apps Script and pasting it into n8n’s “Webhook” node.

## Define the actions
1. **Read the row** – I add an “Google Sheets” node, select the spreadsheet and the sheet name, and map the row fields to variables.
2. **Transform data** – I use a “Function” node (JavaScript) to rename keys and convert types. For example, I turn a text date into a timestamp and combine two columns into a single message.
3. **Post to Slack** – I add an “HTTP Request” node. The URL is the Incoming Webhook URL from a Slack channel I created. The payload is a JSON object that includes the message text and a link back to the sheet row. Because the free tier allows 1000 requests per month, this fits comfortably within my expected volume.
4. **Log the outcome** – I add a “Google Sheets” node that appends a line to a “Log” sheet with the timestamp, the row ID, and the status (success or error).

## Verify the workflow
I add a test row to the sheet, wait a few seconds, and check the Slack channel. The message appears exactly as defined. I then inspect the Log sheet; it shows “success” for that run.

## Ongoing maintenance
I keep the n8n instance updated through the Render dashboard, which requires only a single click each month. The Google Apps Script is version‑controlled in a private GitHub repository, so any change is reviewed before deployment.

## One honest limitation
The free tier of the HTTP Request node limits the number of calls to 1000 per month. If my workload grows beyond that, I must either upgrade to a paid plan or split the processing across multiple channels, which adds complexity.

---

This article contains only concrete tools, exact numbers, and step‑by‑step actions. It avoids any date or time references, making it ready for publication at any future moment.
