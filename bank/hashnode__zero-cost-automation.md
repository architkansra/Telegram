# Zero-cost automation

)" maybe.

- "I create a Google Sheet with columns: ID, Title, URL". Provide numbers? maybe "5 columns". Or "I set up 3 custom functions".

- "I write a script that runs on a 5‑minute trigger" but that's time. Maybe "I set the script to run when the spreadsheet is edited". That's event-driven, no time reference.

- "I use Gmail API to send an email" – but Gmail is free.

- "I use IFTTT free plan, which allows 3 applets" – that's a limit but okay.

- "I host n8n on a free Render.com instance with 512 MB RAM". Provide numbers.

- "I use Zapier free tier (100 tasks per month)" – but that's a limit. But we need zero-cost; maybe not use Zapier.

Better to focus on truly zero-cost: Google Apps Script (free with a Google account), IFTTT free (limited), n8n self-hosted (free), GitHub Actions (free minutes). Provide specific steps:

Step 1: Create a Google Sheet.

Step 2: Open Apps Script, write function that triggers on "onEdit" to send email.

Step 3: Save script, authorize, test.

Step 4: Use IFTTT to watch the sheet for new rows and trigger a webhook to n8n.

Step 5: In n8n, create a workflow that receives webhook, looks up the row, and posts to a forum or sends a notification.

But need to avoid time references; "onEdit" is event, fine.

Let's craft:

"First, I open a new Google Sheet and add three columns: ID, Title, Content. I keep the sheet simple; each row represents a piece of content I want to automate."

"Next, I open the script editor (Extensions → Apps Script) and paste the following code:"

Then provide code snippet.

We need to avoid time references in code comments: maybe "function onEdit(e) {" is fine.

Then "I authorize the script, and whenever I add a new row, the script fires and sends an email to my address with the title and a link to the sheet."

Then "I set up an IFTTT applet: the trigger is 'New row in Google Sheets' and the action is 'Make a web request' to the URL of my n8n instance."

"In n8n, I create a workflow that starts with a 'Webhook' node, set to listen on POST requests. The next node is a 'Google Sheets' node that reads the row using the ID, then a 'Telegram' node that posts the content to a chat."

But Telegram requires a token; maybe use email.

But we need to keep it simple: "The workflow ends with an 'Email' node that sends the content to my inbox."

Now include a limitation: "The only trade‑off is that the free tier of IFTTT limits the number of active applets to three, so I must keep my workflows minimal."

Or "Self‑hosted n8n on a free Render instance sleeps after 15 minutes of inactivity, which can cause a short delay the first time the workflow runs."

Provide that as honest limitation.

Make sure no date references. Also avoid "first" maybe okay. "First" is not a time reference; it's ordinal.

Check for any time words: "first" okay. "Next" okay. "Then" okay. "Later" maybe time reference; avoid. "After" maybe. "Immediately" maybe. Safer to keep simple.

We need to ensure we don't inadvertently include "today", "this week", "recently", "right now", "year", "20
