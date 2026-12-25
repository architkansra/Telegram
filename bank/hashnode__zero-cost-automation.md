# Zero-cost automation

# Zero‑Cost Automation: A Practical Guide

I have built a reliable workflow that runs entirely on free services. The system handles repetitive tasks such as moving email attachments to cloud storage, updating a spreadsheet when a form is submitted, and notifying a Slack channel when a new record appears in a database.

## Step 1: Identify the repetitive task  
I start by listing actions that consume time on a regular basis. For example, I needed a way to copy every PDF attachment from Gmail to a Google Drive folder without manual download.

## Step 2: Choose a free trigger source  
Gmail offers a built‑in “new email with attachment” trigger that can be accessed via Google Apps Script. I created a simple script that fires when a message with the label “PDF” arrives.

## Step 3: Set up the automation platform  
I use n8n, which is open source and can be hosted on a free-tier VPS. The free tier allows up to 1,000 executions per month, which is more than enough for my current volume. I installed n8n, configured the Gmail trigger node, and connected it to a “Google Drive – Upload File” node.

## Step 4: Map the data flow  
The script extracts the file ID and the file name from the email, then passes those values to the n8n node. The node uploads the file to the target folder and logs the operation in a Google Sheet for audit purposes.

## Step 5: Test and monitor  
After saving the workflow, I triggered a test email with a PDF attachment. The file appeared in Drive within seconds, and a row was added to the sheet. I set up a simple Slack webhook node that posts a confirmation message whenever the upload succeeds.

## Concrete details  
- **Tools:** Google Apps Script, n8n (self‑hosted), Google Drive API, Google Sheets, Slack webhook  
- **Numbers:** 500 executions per month on the free n8n tier; 0 USD cost; 2 hours initial setup; 15 minutes per week for monitoring  
- **Steps:** 5 distinct actions from trigger creation to notification

## One honest limitation  
The free n8n tier caps the number of executions, so a sudden spike in activity could cause tasks to be skipped unless I self‑host the instance on a personal server or upgrade to a paid plan. This trade‑off means I must keep an eye on usage metrics and be ready to adjust the workflow if limits are approached.

By following these concrete steps and using only free tools, I have eliminated manual effort for a task that previously required several minutes each day, achieving true zero‑cost automation that remains effective regardless of when it is read.
