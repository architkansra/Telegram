# Zero-cost automation

# Zero-Cost Automation: A Practical Setup That Runs on Free Tiers

I used to pay for a mid-tier workflow platform that charged me monthly to move data between three apps. After auditing my usage, I discovered I was using less than ten percent of its features. I rebuilt the same system using only free tools, and it runs without missed triggers.

Here is the exact stack I use, what each piece costs, and how to put it together.

## The core stack

These are the tools I rely on. All have permanent free tiers or are open source.

**GitHub Actions**
Free for public repositories. Private repositories get 2,000 minutes per month at no charge. I use it for scheduled jobs that run on a cron schedule. A typical automation script finishes in under two minutes, so one repository can handle dozens of weekly tasks without touching the limit.

**n8n (self-hosted)**
The source-available version is free to self-host. I run it in a Docker container on an old laptop that sits on my desk. It handles visual workflow building: when a webhook receives data, n8n processes it and sends it to the next app. Because I host it myself, there are no per-task fees.

**Google Apps Script**
Completely free with a Google account. It runs server-side JavaScript that can read Google Sheets, write to Google Docs, send Gmail, and trigger on form submissions. I use it for document generation and email routing.

**Python with cron**
If you have any always-on machine—a Raspberry Pi, an old desktop, or a cheap VPS—you can run Python scripts on Linux cron. This costs nothing beyond electricity you are already paying for.

## Example: automated invoice delivery

This is the workflow I run most often. It takes a client submission and turns it into a PDF invoice without any manual steps.

Step 1: Create a Google Form with fields for client name, email, amount, and due date.

Step 2: Link the form to a Google Sheet so responses land in rows.

Step 3: Open the sheet, go to Extensions > Apps Script, and paste a script that triggers on form submit. The script reads the row, creates a new Google Doc from a template, replaces placeholder text with the client data, exports the doc as a PDF, and emails it to the client using GmailApp.

Step 4: Set the trigger to run on every form submission.

Cost: zero. Time saved: roughly fifteen minutes per invoice. Volume: about eight invoices per month, which means two hours recovered monthly.

## Example: cross-posting new content

When I publish a new article, I want it shared on social platforms without opening each app.

I wrote a Python script that reads an RSS feed, compares the latest entry against a local text file of already-posted links, and if there is a new entry, it posts to the platforms I use through their free API tiers.

I wrapped that script in a GitHub Actions workflow with a cron schedule set to run every six hours. The workflow checks out the repository, installs Python dependencies, runs the script, and commits back the updated text file if anything changed.

Because the job runs for under two minutes, it fits comfortably inside the free monthly minute allowance.

## Honest limitation

The trade-off is that you become the system administrator. When an API key expires, a platform changes its authentication method, or your self-hosted n8n container stops after a power outage, there is no support ticket to open. You fix it yourself, or the automation stops. Paid services absorb that maintenance; free tools push it onto you.

## Getting started without spending money

Pick one repetitive task that takes you five to ten minutes and happens at least once a week. Map the inputs and outputs. Choose the cheapest tool that can connect them—often Google Apps Script if you
