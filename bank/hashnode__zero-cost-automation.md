# Zero-cost automation

# Zero‑Cost Automation: A Practical Blueprint

I wanted to automate repetitive tasks without spending any money, so I built a stack entirely from free services that anyone can assemble without a budget.

## 1. Define the workflow
I start by listing the manual steps I repeat daily, such as moving data from a form response to a spreadsheet and then sending a notification. I write these steps on a simple checklist to keep the scope clear.

## 2. Set up a free trigger
I use a Google Apps Script attached to a Google Sheet. The script contains a `ClockTrigger` that runs every six hours, checking for new rows. The script itself is free, and the trigger consumes only the built‑in execution time, which is well within the free quota.

## 3. Process the data with a no‑cost platform
The script parses the new rows and writes the results to another sheet. To avoid manual copying, I added a second Apps Script that reads the populated sheet and calls the free webhook endpoint of IFTTT. IFTTT’s free plan allows up to five applets, and each applet’s scheduled trigger uses less than one task per run, keeping my usage far below the daily limit.

## 4. Deliver the notification without cost
IFTTT forwards the webhook to a free SMS service (via a Google Voice number) or to a free Discord webhook. Both services have no per‑message charge for low‑volume use, so the notification reaches me without any fee.

## 5. Automate cleanup with GitHub Actions
Every night I run a GitHub Actions workflow that archives old entries from the spreadsheet and purges temporary files from my local machine. The free tier of GitHub Actions provides 2,000 minutes of execution time per month, more than enough for a simple nightly job.

## 6. Monitor and adjust
I review the usage metrics in each free console weekly. If a task approaches its limit, I split the workflow into two smaller steps or add a delay to reduce the frequency of triggers.

### Concrete numbers and tools
- Google Apps Script: 0 $ (free)
- IFTTT free plan: 5 tasks per day, 0.5 tasks per scheduled run
- GitHub Actions free tier: 2,000 minutes per month, 0 $ 
- Google Sheets: 0 $ (free up to 5 GB storage)
- Discord webhook: 0 $ (free)

### One honest limitation
The free tiers impose caps on task volume and update frequency. To stay within those limits I must design my flows to run no more than a few times per day and keep the number of active applets under the allowed threshold. This trade‑off means I cannot achieve truly real‑time automation without paying for a higher‑tier service.

By chaining these zero‑cost tools, I have a fully automated pipeline that moves data, sends alerts, and cleans up without any monetary outlay, and the same blueprint works equally well months from now.
