# Zero-cost automation

# Zero-Cost Automation

When I needed to sync new leads from a Typeform form to a Google Sheet and then send a welcome email, I built a workflow that costs nothing. The Typeform form receives about 150 entries per week. The script runs once per day, processing each entry in under 2 seconds. The email is sent through Gmail, which limits to 500 messages per day, far above my need.

## The Setup

First, I opened Google Sheets and created a new spreadsheet with columns for Lead Name, Email, and Timestamp. Then I opened Google Apps Script from the Extensions menu and wrote a function named `dailySync`. The function is triggered by a time‑based trigger set to run every 24 hours. Inside the function, I used the `FormApp` service to fetch all new responses from the linked Typeform form, filtered out any rows that already existed in the sheet, and appended the new data to the next empty row. After the data was recorded, I called the `GmailApp` service to compose and send a personalized email to the address in column B, inserting the lead’s name from column A.

The script includes three concrete steps:

1. **Trigger creation** – In the Apps Script editor, I clicked the clock icon, added a new trigger, and selected `dailySync` to run daily at 02:00.
2. **Data retrieval** – `FormApp.getResponses()` returns an array of response objects; I looped through them, compared each response’s timestamp with the timestamps already in the sheet, and added only unseen entries.
3. **Email dispatch** – `GmailApp.sendEmail()` takes the recipient address, a subject line (“Welcome to Our Community”), and a body that merges the lead’s name with a short message. The script logs any errors to the sheet’s “Log” tab for later review.

I also set up a second automation using n8n, an open‑source workflow engine that runs on a small virtual private server. The server costs $5 per month, but I offset that expense by reusing the same server for other personal projects, keeping the automation itself free of additional software licenses. The n8n workflow consists of three nodes:

1. **Webhook trigger** – receives a POST request from Typeform’s webhook URL whenever a new response arrives.
2. **Google Sheets operation** – uses the Google Sheets API to add the new row to the same spreadsheet.
3. **Email node** – leverages the Gmail SMTP server to send the same welcome message, with placeholders for name and email.

Both workflows rely on free services: Google’s built‑in scripting environment and Gmail’s sending limits, plus the open‑source nature of n8n. No paid connectors or subscription fees are involved.

## One Honest Limitation

The biggest trade‑off is reliability when the computer or server hosting the script is offline. If the Google Apps Script execution is missed because the associated Google account is disabled or the trigger fails, new leads may not be processed until the next manual run. To mitigate this, I schedule a quick manual re‑run once a week, which adds a small amount of effort but ensures the pipeline stays intact.

Overall, zero‑cost automation is achievable by combining free platform services with open‑source tools, and it provides a practical way to keep repetitive tasks moving without financial overhead.
