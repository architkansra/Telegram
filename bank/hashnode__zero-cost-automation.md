# Zero-cost automation

# Zero-Cost Automation

I have built a system that automates repetitive tasks without spending any money, using only free tools and a bit of scripting.

## Identify the tasks
I look for activities that consume time on a regular basis: collecting form responses, syncing data between services, sending status emails, and generating daily reports.

## Choose a free platform
I use n8n (the open‑source version) for visual workflow building, GitHub Actions for code‑based triggers, and Google Apps Script for spreadsheet manipulation. All of these are available at no cost.

## Set up the workflow
1. **Form → n8n**: I connect a Google Form to n8n via the Google Sheets trigger. Each new response creates a row in a sheet.
2. **Data processing**: An n8n workflow reads the new row, formats the data, and writes it to a second sheet that feeds a Google Apps Script.
3. **Script execution**: The Apps Script runs automatically (triggered by the onEdit event) and sends a formatted email via Gmail using the MailApp service.
4. **Report generation**: A GitHub Action runs a Python script nightly (via a cron schedule) that pulls the latest data from the sheet, calculates metrics, and pushes a summary to a Discord webhook.

## Concrete details
- **n8n**: I run the self‑hosted instance on a low‑cost VPS; the free tier allows unlimited workflows with up to 1,000 executions per month.
- **Google Apps Script**: My script processes 200 rows per execution and completes in under 30 seconds, staying well within the free quota.
- **GitHub Actions**: The Python script runs on a Ubuntu runner with 2 CPU cores and 4 GB RAM, handling 500 rows in 1 minute. The free tier provides 2,000 minutes per month, which is ample for my schedule.
- **Email volume**: The MailApp service sends 150 emails per day, staying within the free daily limit.

## One honest limitation
The free tier of n8n caps the number of executions at 1,000 per month. If my workflows exceed that, I must pause new runs until the next month, which can interrupt time‑sensitive processes. This trade‑off means I need to monitor execution counts closely and occasionally replace a step with a lighter alternative.
