# Zero-cost automation

# Zero‑Cost Automation

## Introduction  
I discovered that a handful of free tools can handle repetitive tasks without spending a dime. In this guide I walk through a complete workflow that I built, using only services that require no payment.

## Step 1: Choose a trigger  
I used a Google Sheet as the entry point. Whenever a new row is added, the sheet fires a script.

## Step 2: Write the automation script  
I opened the script editor attached to the sheet and wrote a short Apps Script. The script reads the new row, extracts the needed fields, and sends an email to a predefined address. I kept the code under 30 lines and used only built‑in services, so no extra cost was incurred.

## Step 3: Set up the email template  
I created a simple HTML email template stored in a separate sheet. The script pulls the template, replaces placeholders with values from the new row, and sends the final message. This approach lets me change the wording later without touching the code.

## Step 4: Add a delay for rate limits  
I inserted a `Utilities.sleep(2000)` call after each email send. This pause ensures I stay within the free quota of 100 emails per day provided by the consumer email service I use.

## Step 5: Monitor execution  
I added a log entry to a “Log” sheet each time the script runs. The log records the timestamp, row ID, and status (success or failure). I can review the log later to spot any issues.

## Tools and numbers I used  
- Google Sheets (free) – used for both data entry and script storage.  
- Google Apps Script – free, runs within the Google ecosystem.  
- Gmail (free) – used as the email sender.  
- Total setup time: about 45 minutes.  
- Expected workload: up to 200 rows per month without hitting any quota.

## One honest limitation  
The free tier of Gmail imposes a daily sending limit, so if I exceed 100 emails in a single day the script will start failing. To avoid this, I schedule the row additions to spread the workload evenly, which adds a small amount of manual coordination.

## Trade‑off  
Because I rely on a free email service, I cannot send bulk messages larger than the daily cap. If my needs grow beyond that, I would need to consider a paid email provider, which introduces a cost element.

## Conclusion  
By combining a simple spreadsheet trigger with a short Apps Script, I have built a zero‑cost automation that saves me hours of manual work. The system is easy to replicate, requires no subscription, and can be adapted to many other repetitive tasks.
