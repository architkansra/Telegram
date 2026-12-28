# Zero-cost automation

# Building Zero-Cost Automation: My Stack and What Actually Breaks

I stopped paying for automation tools after my monthly bill reached $89 for workflows that mostly moved rows between spreadsheets. I rebuilt the same system for zero dollars using tools that do not require a credit card to start. Here is exactly how I did it, what I run, and where it still falls short.

## The zero-cost stack I actually use

I run everything on hardware I already own: an old laptop sitting on a shelf, plus accounts I already had for other reasons. No cloud subscriptions, no trial periods that expire, and no "free for three months" traps.

**Core tools:**
- **n8n** (self-hosted via Docker): The workflow engine. I run it in a container on the old laptop.
- **GitHub Actions**: Scheduled triggers for scripts that need to run when my laptop is asleep.
- **Google Apps Script**: Glue code that writes to Sheets and sends email without a server.
- **Python 3 + cron**: Lightweight scraping and file manipulation on the laptop.
- **SQLite**: Zero-configuration database for storing state between runs.

## A concrete automation I run every day

I monitor a public listing page for changes and get notified when something new appears. Here is the exact flow:

1. **Trigger**: A GitHub Action cron job wakes up at 06:00 UTC and runs a Python script.
2. **Fetch**: The script requests the target HTML page and extracts three fields using BeautifulSoup: title, price, and timestamp.
3. **Compare**: It compares the extracted fields against a row in a local SQLite database. If any field is different, it flags the record as new.
4. **Notify**: The script sends an HTTP POST to my self-hosted n8n instance. n8n receives the payload, formats a message, and sends it to my email through an SMTP node.
5. **Archive**: Google Apps Script appends the same data to a spreadsheet I use for long-term tracking.

Numbers from my setup:
- The Python script runs in roughly 12 seconds.
- n8n handles about 300 workflow executions per week on this hardware without slowing down.
- Google Apps Script writes up to 100 rows per day before hitting its daily quota, which is enough for my use case.
- The old laptop idles at around 15 watts, so the electricity cost is effectively part of my existing household bill.

## How to start your own zero-cost system

If you want to replicate this, start here:

**Step 1: Pick one repetitive task.**  
Choose something you do manually at least twice a week. Examples: copying form submissions into a spreadsheet, checking a website for updates, or resizing images after upload.

**Step 2: Choose the cheapest trigger.**  
If your computer is always on, use cron or Task Scheduler. If it sleeps, use GitHub Actions or a similar free scheduled runner. Do not buy a VPS just to run a timer.

**Step 3: Move data between free tools.**  
Use n8n if you want a visual workflow builder. Use Google Apps Script if you already live in Google Workspace. Use plain Python if you prefer code over drag-and-drop nodes.

**Step 4: Store state somewhere persistent.**  
Automation breaks when it forgets what it did last time. SQLite is free, serverless, and fits in a single file. A Google Sheet works too, but it is slower for frequent reads.

**Step 5: Add one notification channel.**  
Email is the simplest. Slack and Discord have free webhooks. Telegram bots are free to create. Pick one and hardcode it so you do not have to decide every time.

## The honest limitation

Zero-cost automation
