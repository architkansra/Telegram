# Zero-cost automation

# Zero-Cost Automation: How I Run Repetitive Work for Free

I run a small stack of automations that move data between apps, send reminders, and update spreadsheets, and the monthly bill is zero. No credit card on file, no trial that quietly converts. This article is the playbook I wish I had when I started: what "zero-cost" actually means, the tools I rely on, one concrete workflow you can copy, and the place where free stops being free.

## What "Zero-Cost" Actually Means

There are three honest categories, and confusing them is how people end up surprised by a bill.

1. **Free tiers with hard limits.** Zapier's free plan covers 100 tasks per month. Make covers 1,000 operations per month. IFTTT covers 2 applets. These are real products with real ceilings, and they are fine for personal or low-volume work.
2. **Open-source, self-hosted.** n8n, Node-RED, and Huginn are free to run. The cost moves from subscription to hardware and attention. A Raspberry Pi 4 or an old laptop handles most personal workloads.
3. **Built-in scripting.** Google Apps Script gives 90 minutes of execution time per day per user. GitHub Actions gives 2,000 minutes per month on free accounts. These are already paid for by other things you use.

The trick is matching the job to the category. High-volume, simple, trigger-based work fits a free tier. Stateful, branching, or sensitive work fits self-hosted. Glue between Google products fits Apps Script.

## My Stack

- **n8n** self-hosted on a Raspberry Pi 4 for anything with branches, retries, or secrets.
- **Google Apps Script** for anything that starts or ends in Sheets, Gmail, or Drive.
- **Make** (free tier) for quick prototypes I am not sure I will keep.
- **GitHub Actions** for scheduled jobs and small data pulls.
- **cron** on the Pi for the boring, predictable stuff.

I keep each tool to one job. Mixing two automation tools for the same workflow is how I created debugging nightmares in the past.

## A Concrete Workflow: Invoice Reminder

This is the automation that saves me the most time per line of code. It runs entirely on free tiers.

**Goal:** When a row in a Google Sheet is marked "sent" and has no "paid" date after 14 days, send a follow-up email and log it.

**Step 1 — Trigger in Apps Script.** I use an `onEdit` trigger on the sheet. When the status column changes to "sent", it records the timestamp in a hidden column.

**Step 2 — Daily check.** A time-driven Apps Script function runs once a day. It scans rows where status is "sent", paid date is empty, and sent date is older than 14 days. For each match, it POSTs a small JSON payload to an n8n webhook URL.

**Step 3 — n8n handles the email.** The webhook receives the payload, formats a reminder using a template node, and sends via Gmail OAuth. A second branch writes "reminder sent" and a timestamp back to the sheet via the Google Sheets node.

**Step 4 — Failure handling.** If the Gmail send fails, n8n retries twice, then writes "FAILED" to a status column instead of silently dropping it.

Setup time was about 90 minutes the first time, mostly OAuth consent screens. Maintenance since has been near zero.

## The Numbers That Matter

- 100 tasks/month is roughly 3 per day. If your workflow fires more than that, Zapier's free tier is not your tool.
- Make's 1,000 operations/month sounds generous until you learn that a single scenario with 5 modules consumes 5 operations per run.
- Apps Script's 90 minutes/day is
