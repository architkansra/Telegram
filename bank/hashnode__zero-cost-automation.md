# Zero-cost automation

# Zero-Cost Automation

I built a zero‑cost workflow that handles repetitive tasks without paying for software or services. The system relies on free tiers of widely available tools and a handful of simple scripts.

## Identify the repetitive task  
I start by listing any manual step that occurs more than once a day, such as pulling data from a web form, moving rows between spreadsheets, or sending a reminder email. In my case the task was copying new subscriber information from a landing‑page form into a Google Sheet and triggering a welcome email.

## Choose a free trigger service  
I use IFTTT’s free tier, which allows up to three active applets. Each applet can fire a webhook or an email when a new row appears in a Google Sheet. The free plan gives 3 applets and up to 500 actions per month, which is sufficient for low‑to‑moderate volume.

## Write a small script for the core logic  
I wrote a Google Apps Script that reads the new row, extracts the email address, and calls the Gmail service to send a personalized welcome message. The script runs on a simple trigger that activates each time the sheet is edited, costing no execution time beyond the free quota of 90 minutes per day.

## Connect the script to the trigger  
In IFTTT I created an applet: “If a new row is added to the Google Sheet, then send a webhook request to https://script.google.com/macros/s/…/exec”. The webhook endpoint is the Apps Script URL. This link costs nothing and works within the free quota.

## Test and verify  
I added a dummy row to the sheet, watched the script execute in the Apps Script editor logs, and confirmed that the welcome email arrived within a minute. I repeat this verification after any change to the script or the sheet layout.

## Monitor usage  
The free IFTTT account shows a dashboard with the number of actions used each month. I keep an eye on this number; when it approaches the 500‑action limit I either prune unnecessary applets or switch to a self‑hosted solution.

## One honest limitation  
The main trade‑off is the caps on the free tiers. If the volume of rows grows beyond the 500‑action monthly limit, the workflow stops until the next month or until I upgrade to a paid plan or run the script on a personal server, which introduces additional maintenance overhead.

## Summary of steps  
1. List the manual repetitive step.  
2. Pick a free trigger service (e.g., IFTTT free tier).  
3. Write a lightweight script (Google Apps Script, Python on a free VM, or a Bash cron job).  
4. Connect the script to the trigger via a webhook or API call.  
5. Test the end‑to‑end flow.  
6. Monitor the free quota and adjust as needed.  

This approach lets me automate tasks at zero monetary cost while staying within the limits of the free services I rely on.
