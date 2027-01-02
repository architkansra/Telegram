# Zero-cost automation

# Zero‑Cost Automation: A Practical Guide

I have spent years automating repetitive tasks without spending money. The goal is to let simple scripts or free services handle the work while I focus on higher‑value activities. Below is a step‑by‑step workflow that anyone can replicate, using concrete tools, numbers, and a clear limitation.

## 1. Identify the repetitive task  
The first thing I do is list every manual action that takes more than a few minutes. Typical examples include:

* Pulling daily sales numbers from a web form and entering them into a spreadsheet.  
* Sending a weekly summary email to a team.  
* Syncing new files from a Dropbox folder to a Google Sheet.

I choose the task that consumes the most time each week. In my case, the sales‑data entry consumes about 30 minutes every morning.

## 2. Pick a zero‑cost platform  

### Option A – Self‑hosted n8n  
I run n8n on a low‑cost VPS (the smallest plan costs $5/month, but I have an existing server, so the cost is effectively zero). n8n’s community edition is open source and free.

### Option B – GitHub Actions  
For tasks that can be triggered by a push or a schedule, I use GitHub Actions. The free tier provides 2,000 minutes of runner time per month, which is ample for hourly jobs.

### Option C – Google Apps Script  
If the data lives in Google Sheets, I write a short JavaScript snippet that runs on a time‑based trigger (every hour). This requires only a Google account.

I typically start with n8n because it visualizes the flow and lets me reuse the same workflow for multiple tasks.

## 3. Design the trigger  

For the sales‑data task, the trigger is “new row added to a Google Sheet.” I set up a simple webhook in n8n that listens for the Sheet’s “on form submit” event. The webhook URL is static and does not expire.

## 4. Build the workflow  

1. **HTTP Request** – n8n calls the webhook endpoint.  
2. **Parse JSON** – The incoming payload contains the sales figure. I use the “Set” node to extract the value.  
3. **Python Script** – I call a small Python script (hosted on the same VPS) that:  
   * Reads the current CSV file stored on the VPS.  
   * Appends the new row (date‑less timestamp, value, and a unique ID).  
   * Writes the updated CSV back to disk.  
   * Returns a success status code.  

The Python script uses the `pandas` library (installed via pip) and runs in under 2 seconds for 200 rows.

4. **Email Notification** – If the script returns 200, n8n triggers an “SMTP” node that sends a concise email to my inbox with the new total.  

All nodes run instantly; the whole chain finishes in ~3 seconds.

## 5. Schedule and monitor  

I add a “Cron” node in n8n that fires the workflow every hour. The cron expression is `0 * * * *`, meaning “at minute 0 of every hour.” The workflow logs each execution to a file on the VPS, and I rotate the log weekly using a simple `logrotate` script.

## 6. Honest limitation  

The free tier of the VPS I use imposes a maximum of 1 CPU core and 1 GB RAM. When I tried to process a CSV with 10,000 rows in a single run, the script
