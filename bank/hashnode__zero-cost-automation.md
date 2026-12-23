# Zero-cost automation

# Zero-Cost Automation: The Stack I Actually Use

I run a handful of automations that cost me zero dollars in software subscriptions. That does not mean they are free. They cost attention, patience, and the occasional evening when a selector changes and a flow stops working. I accept that trade because the jobs are small, the failure cost is low, and I would rather own a fragile script than rent a polished one.

The rule I use before automating anything is simple: if a task happens less than ten times a week, or if a missed run would cause real damage, I leave it manual. Zero-cost automation is best for low-stakes repetition: collecting leads, monitoring prices, moving files, sending reminders, and checking whether a page changed.

## What "zero cost" means to me

Zero cost means no recurring software bill. It does not mean no hardware, no learning curve, and no maintenance. I use services with free tiers, open-source tools I can self-host on hardware I already own, and built-in automation features inside tools I already pay for in some other context. If a flow needs a new paid account to stay alive, I usually kill it and replace it with a simpler version.

I also keep a manual fallback for every automation. A spreadsheet, a checklist, or a five-minute manual routine is enough. If the automation breaks, the work still gets done, just slower.

## The stack

**Google Apps Script + Google Sheets**
This is my default glue. Sheets is the database and Apps Script is the worker. A form submission can write a row, call an external API, and send an email without a separate backend. Apps Script has a six-minute execution limit per run, so I keep jobs small and idempotent. For anything that needs more time, I split it into chunks and store progress in a sheet cell.

**GitHub Actions**
I use Actions as a free cron server. A workflow file can run a Python script every day, scrape a page, compare the result, and open an issue or send an alert if something changed. When the repository is public and contains no secrets, Actions minutes are not a practical limit for small jobs. When I need secrets, I use repository secrets and keep the job under a few minutes.

**Make or Zapier free tier**
I use these for fast, visual glue between services I do not want to code. Make gives me 1,000 operations per month on the free plan; Zapier gives me 100 tasks per month. I reserve them for simple bridges, such as "new form response -> create a task," and I avoid long chains because one runaway loop can burn a month of quota in an afternoon
