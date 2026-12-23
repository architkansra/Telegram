# Automation side hustles

# Automating a Side Hustle: A Practical Guide

I have turned a handful of repetitive tasks into modest income streams by building lightweight automations that run on a schedule. The core idea is simple: locate a manual process you can do in 15‑30 minutes, replace it with a script or workflow, and let it run while you focus on higher‑value work.

## 1. Choose a micro‑task to automate  
I looked for a task that required me to collect contact information from public directories and paste it into a spreadsheet. The manual effort was about 20 minutes per batch, and I could repeat it several times a week.

**Tools I used**  
- Python 3.11 with the `requests` and `beautifulsoup4` libraries for HTTP calls and HTML parsing.  
- `pandas` to write cleaned data directly to a Google Sheet via the Sheets API.  
- A free-tier AWS Lambda function to host the script, triggered by a CloudWatch event every 6 hours.

**Steps**  
1. Write a function that fetches a page, extracts the relevant rows, and normalizes the data.  
2. Add error handling for occasional 429 responses; I pause for 30 seconds and retry up to three times.  
3. Deploy the script to Lambda, set the CloudWatch rule, and grant the function permission to write to the target Sheet.  
4. Verify the first run, then let it execute automatically.

**Result**  
The script processes roughly 500 rows per hour and costs about $3 per month in compute fees. I save roughly 3 hours each week, which translates into an extra $150 of billable time if I charge $50 per hour for consulting work.

## 2. Create a “set‑and‑forget” revenue generator  
Another side hustle I built is an automated email outreach system for freelance writers looking for pitches. The workflow runs on Make (formerly Integromat) and uses the Gmail API.

**Tools**  
- Make scenario with a Google Sheet as the data source (new rows represent fresh leads).  
- Gmail API for sending personalized emails.  
- A simple Python script that pulls a list of 200 potential email templates and randomizes the greeting.

**Steps**  
1. Populate the Google Sheet with lead names, domains, and a column for the template ID.  
2. In Make, set a watch on the sheet; when a new row appears, the scenario triggers.  
3. The scenario runs the Python script, fills in the placeholders, and sends the email via Gmail.  
4. Log each send attempt; if an email bounces, the scenario marks the row as “needs review”.

**Result**  
Each email costs roughly $0.01 in API usage, and I send about 150 emails per month, keeping the total expense under $2. The response rate is about 8 %, which brings in an extra $300 of freelance contracts each month.

## 3. Honest limitation  
The main trade‑off is ongoing maintenance. Scripts that scrape websites or rely on third‑party APIs can break when the source layout changes or when authentication tokens expire. I spend roughly 2–3 hours each month updating selectors or renewing credentials, which eats into the time I save. This upkeep is the price of a truly hands‑off income stream.

By focusing on low‑complexity tasks, using inexpensive cloud services, and automating the execution schedule, I have turned ordinary chores into repeatable revenue sources. The process is repeatable for anyone willing to invest a few initial hours in building the automation, then let it run
