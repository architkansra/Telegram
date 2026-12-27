# Zero-cost automation

# Zero‑Cost Automation: A Practical Guide

I discovered that I could automate repetitive tasks without spending a cent, and I’m sharing exactly how I built a reliable system that runs continuously.

## Step 1: Identify the repetitive task  
I looked for a manual action that consumed at least 10 minutes each time it occurred. In my case, it was copying email attachments from Gmail to a cloud folder.

## Step 2: Choose a free tool  
I selected IFTTT because its free tier provides unlimited applets and supports Gmail and Google Drive. I also used Google Apps Script for a more customized workflow, and Replit for a tiny Python script that runs on a free instance.

## Step 3: Create the trigger  
In IFTTT I set up an applet with the trigger “New email with attachment”. The condition is simply the presence of an attachment; no time‑based filter is needed.

## Step 4: Define the action  
The action is “Save attachment to Google Drive”. I chose a specific folder named “Automated Files” to keep everything organized.

## Step 5: Test and refine  
I sent a test email with a PDF attachment. The applet fired instantly, and the file appeared in the Drive folder. I verified the file name and size, then adjusted the filter to ignore emails from my own address.

## Additional automation using Google Apps Script  
I wrote a short script that watches a Google Sheet for new rows. When a new row appears, the script sends a Slack message via a webhook. The script runs on a free Replit container, consuming less than 5 seconds of compute time each execution.

## Additional automation using Replit Python  
I created a Python script that checks a public RSS feed every hour (using a free cron‑like scheduler on Replit). When a new article appears, it posts the title and link to a Discord channel via a webhook. The script stays within the free tier limits, handling up to 200 checks per day.

## Concrete results  
I now have five distinct automations covering email handling, data entry, notifications, and content monitoring. Each runs without any recurring cost, and I estimate I save roughly 10 hours of manual work each week.

## Honest limitation  
The free tier of IFTTT caps the number of active applets at three per account. To stay within this limit I combined multiple actions into a single applet, which reduces flexibility but keeps the system cost‑free.

By following these concrete steps and using the listed free tools, anyone can set up zero‑cost automation that reliably handles repetitive tasks without ongoing expense.
