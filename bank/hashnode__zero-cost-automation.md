# Zero-cost automation

# How I Automated 12 Hours a Week of Admin Work for Exactly $0

Six months ago I audited my week and found 12 hours disappearing into copy-pasting between tabs, sending follow-up emails, and updating spreadsheets nobody reads. I didn't have budget for Make.com or Zapier's paid tiers. So I set a constraint: automate all of it for zero dollars.

Here's the exact stack, in order of what I built first.

## The inventory that decided what to automate

I logged every repetitive task for one week in a plain text file. Three columns: task, frequency, minutes. Anything above 30 minutes weekly and rule-based got flagged. Anything requiring judgment stayed manual. That filter alone cut my list from 14 tasks to 6.

The six survivors: lead capture from a contact form, sending a welcome email, logging leads to a spreadsheet, weekly client status email, invoice reminders at 7 and 14 days, and backing up notes to a repo.

## Tool 1: Google Apps Script (the workhorse)

Five of the six tasks live inside Google Workspace, so Apps Script was the obvious first pick. It's JavaScript, free, runs on Google's servers, and has built-in triggers.

The contact form on my site is a simple HTML form POSTing to a Google Sheet via Apps Script's `doPost`. The script validates the email with a regex, writes the row, and calls `GmailApp.sendEmail` with a templated welcome message. Total code: 47 lines. Setup time: 90 minutes including reading the docs.

Triggers I use: `onFormSubmit` for real-time logging, time-driven daily trigger at 6 AM for the invoice reminders, weekly trigger for the status email. The daily trigger checks a "due date" column and sends a templated reminder via Gmail with a mail-merge style body built from `SpreadsheetApp.getActiveSpreadsheet().getActiveSheet()`.

One real number: this single script eliminated 7.5 hours a week. The remaining 4.5 hours went to the other tools.

## Tool 2: GitHub Actions for the backup cron

My notes live in markdown files in a private repo. I wanted a daily snapshot with a timestamp. GitHub Actions gives 2,000 free minutes per month on private repos. My workflow is 11 lines of YAML: checkout, run a small Python script that renames files with a date prefix, commit, push. Runs at 2 AM UTC. Cost: $0. I've never come close to the minute limit.

The Python script is 23 lines and uses only the standard library. No dependencies means no breakage when a package updates.

## Tool 3: IFTTT for the glue between SaaS tools

IFTTT's free tier allows 2 applets. I used one: new Stripe payment → append row to a Google Sheet via webhook. The second: new row in a specific sheet → push notification to my phone via the IFTTT app. That second one exists because I genuinely forget to check the sheet. It's a notification, not automation of the task itself, but it removed the mental load.

Zapier's free tier (5 zaps, 100 tasks/month) would have been cleaner, but 100 tasks/month didn't cover my volume. IFTTT's unlimited-run applets fit better for high-frequency, low-complexity flows.

## Tool 4: A 40-line Python script on a free cron

The weekly client status email needed data from three sources: a project tracker in Notion, time logged in Toggl, and open invoices. No single free tool connects all three. So I wrote a script using the Notion API, Toggl API, and Stripe API, all free to access. It runs on a free tier of Render as a cron job (750 free hours/month, which covers a 2-minute weekly run roughly 52 times). Output is a markdown email sent via the Gmail API.

This one took 6 hours to build and saves 90 minutes a week. Payback: about 4 weeks. I'm aware that's a bad hourly rate. I built it anyway because the status email was the task I dreaded most, and dread has its own cost.

## The honest trade-off

Zero-cost automation is not free. It's paid in maintenance time and fragility. My Apps Script has broken twice: once when Google changed the `MailApp` quota behavior, once when a column index shifted after I added a new field. Each fix took 45 minutes. The GitHub Action broke once when a token expired. The Render cron silently failed for 3 weeks because I didn't check logs and the free tier sleeps.

The real cost is attention. Paid tools like Make or Zapier have better error handling, retry logic, and support. My stack has none of that. I've accepted that I am the support team, and I check a "health" sheet every Monday where each script logs a heartbeat timestamp. If a timestamp is older than 25 hours, I know something broke.

## If you're starting from zero

Don't build all six at once. Pick the single most annoying task. Automate it with Apps Script if it touches Google Workspace, or a Python script if it doesn't. Run it for two weeks without touching it. If it's still working, automate the next one. The order matters: start with high-frequency low-complexity tasks, not the elaborate multi-API ones. The elaborate ones are satisfying to build and painful to maintain.

My total weekly time saved now is 11 hours. I lost about 1 hour to monitoring and occasional fixes. Net: 10 hours. I'll take that for $0.
