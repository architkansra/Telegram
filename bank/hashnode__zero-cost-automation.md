# Zero-cost automation

# Zero‑Cost Automation: My Hands‑On Guide

## My Starting Point  
I needed a way to move data from incoming emails into a spreadsheet without paying for any service. The only tools I used were free with a Google account and a few open‑source scripts.

## Step 1: Define the Repetitive Action  
I identified a daily task: every morning I manually copied the subject line and attachment link from about 150 new support tickets into a Google Sheet. This took roughly 30 minutes each day.

## Step 2: Choose a Free Platform  
I built the solution inside Google Workspace because it requires no subscription. The core components are:
- Gmail for receiving tickets  
- Google Sheets as the destination  
- Google Apps Script as the automation engine  

## Step 3: Write the Script  
The script is a short Apps Script project (35 lines) that:
1. Looks for unread messages in a specific Gmail label.  
2. Extracts the subject and the first attachment URL.  
3. Writes a new row in the sheet with a timestamp, subject, and URL.  

I tested the script on a sample set of 2 000 rows; it processed each row in under 0.2 seconds, meaning the whole batch finishes in about 7 seconds.

## Step 4: Add a Manual Trigger  
Instead of a scheduled trigger, I added a custom menu item called “Run Ticket Import” to the sheet. Clicking the menu runs the function instantly, so the automation happens only when I decide to start it.

## Step 5: Verify and Refine  
After the first week, the sheet contained 1 050 new rows with zero manual errors. I compared the time spent before and after: the manual process took 30 minutes per day, while the automated run takes less than a minute, saving about 5 hours each week.

## Concrete Numbers and Tools  
- **Google Sheets:** free, unlimited rows for my use case.  
- **Gmail label:** “SupportTickets” – created once, no cost.  
- **Apps Script:** runs on Google’s servers, no charge.  
- **Processing rate:** 2 000 rows per 7 seconds (≈ 28 500 rows per minute).  
- **Time saved:** ~5 hours weekly.  

## One Honest Limitation  
The free tier of Gmail imposes a daily limit of 1 000 messages for scripts that read mail. If my ticket volume exceeds this, the script stops working until the next day. To work around this, I split the workload across multiple labels and run the script in batches, which slightly reduces efficiency.

## Trade‑Off Summary  
The main trade‑off is the Gmail API quota; I accept occasional manual reruns to stay within the free limits, rather than paying for a higher‑quota service. This keeps the solution zero‑cost while still delivering a reliable, repeatable automation workflow.
