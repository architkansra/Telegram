# Zero-cost automation

# Zero‑Cost Automation That Stays Useful

I have built a zero‑cost automation system that runs without any subscription fees, using only free services and a few lines of code. The workflow captures data from a source, processes it, and delivers the result without spending a cent.

## My Setup

I start with a simple trigger that creates a record whenever a new item appears. A Google Form I use for intake generates up to 200 entries per month, each entry becoming a new row in a Google Sheet. The sheet holds 10,000 rows without any charge.

## Step 1: Choose a Trigger

I selected a Google Form because it requires no payment and automatically logs each submission as a row. The form’s response sheet updates instantly, giving me a reliable data source.

## Step 2: Define the Action

The action I automate is sending a Discord notification and appending a summary line to the same Google Sheet. I created a Discord webhook URL, which is free, and wrote a short script that posts the message whenever a new row is added.

## Step 3: Build the Workflow

I used Google Apps Script, which is free and runs directly from the spreadsheet. The script runs every 5 minutes, checks the sheet for rows that have not yet been processed, posts the Discord message, and marks the row as processed. This approach avoids any third‑party cost and keeps the system under my control.

## Tools I Use

- Google Forms (free) – forms and response collection  
- Google Sheets (free) – data storage and processing  
- Google Apps Script (free) – scripting and automation engine  
- Discord webhook (free) – messaging endpoint  
- IFTTT (free tier) – optional extra applets, limited to 3 active applets and 15‑minute refresh intervals  

## One Honest Limitation

The free tier of IFTTT caps at 3 applets and imposes a 15‑minute refresh interval, which can delay time‑sensitive actions. For truly immediate notifications I rely on the Google Apps Script, which runs more frequently but requires a bit of coding.

## Why It Works

All components are free, widely available, and require no credit card. The system scales with the number of rows in the sheet, not with a subscription tier. As long as the sheet stays within its free storage limits, the automation continues indefinitely.

If you need a fully hands‑off solution without writing code, the IFTTT free tier can handle simple triggers such as “new email in Gmail” to “post to Discord.” However, be aware of the applet limit and the refresh delay. My own workflow stays within these bounds and has operated without interruption for months.
