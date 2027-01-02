# Zero-cost automation

# How I Automated 12 Hours of Weekly Work for $0

I run a solo consulting business. Two years ago my calendar was a mess of repetitive tasks — copying invoice data between apps, posting scheduled content, chasing unpaid clients, backing up files. I estimated I was losing roughly 12 hours a week to work a script should have been doing. My budget for fixing this was exactly zero dollars.

Here is the stack I actually built, what it costs, and where it broke.

## The honest starting point

Before automating anything, I wrote down every task I did more than twice a week. That list had 23 items. Then I ranked them by (time spent) × (how much I hated doing it). The top five were: invoicing reminders, lead capture to CRM, social media cross-posting, file backups, and a weekly status email to two retainer clients.

I did not automate the other 18. That is the first lesson — automating a process you do not fully understand just makes the wrong thing happen faster.

## The zero-cost stack

**n8n self-hosted.** I run n8n on a $0 Oracle Cloud Always Free tier instance (2 vCPUs, 1 GB RAM, 200 GB storage). It is not blazing fast, but my workflows are not time-critical. n8n handles webhooks, cron triggers, HTTP requests, and has 400+ native integrations. I chose it over Zapier because Zapier's free tier caps at 100 tasks per month and my lead-capture flow alone burns 30 a week.

**Google Apps Script.** Free with any Google account. I use it for two things: a daily script that scans my Gmail for invoices and logs them to a Sheet, and a trigger that emails me a digest of new rows in a tracking spreadsheet. No cost, no server.

**GitHub Actions.** Free for public repositories (2,000 minutes/month for private). I use a scheduled workflow that runs a Python script every Sunday night to pull analytics from three platforms and commit a markdown report to a private repo. I read it Monday morning over coffee.

**UptimeRobot free tier.** Monitors my n8n instance and pings me if it dies. Free, 50 monitors.

**Cloudflare Workers free tier.** 100,000 requests per day. I use one worker as a simple webhook relay — it receives a form submission from my site, validates it, and forwards a cleaned payload to n8n. This avoids exposing n8n directly.

## The five workflows that matter

**1. Invoice reminders (saves ~2 hours/week).** When an invoice in my Sheet hits day 7 unpaid, n8n sends a polite reminder email with the original invoice attached. Day 14, a firmer one. Day 21, I get a Slack message to handle it personally. I have not chased an invoice manually in over a year.

**2. Lead capture (saves ~1.5 hours/week).** Form submission → Cloudflare Worker → n8n → creates a contact in my CRM (a Notion database via API), sends me a Telegram message with the lead's message, and drops a row in a Google Sheet. Total latency: under 3 seconds.

**3. Cross-posting (saves ~2 hours/week).** I write in Markdown. A GitHub Action watches a folder. When I push a new file, it posts to my blog, then n8n repurposes excerpts for LinkedIn and a newsletter draft. The repurposing is template-based, not AI — I tried AI summaries and they sounded like me after a lobotomy.

**4. File backups (saves ~30 minutes/week).** A cron job on the Oracle instance runs rclone nightly, syncing a designated folder to Backblaze B2 (free tier: 10 GB). I have not thought about backups in months.

**5. Weekly client report (saves ~1 hour/week).** GitHub Action pulls project data, n8n assembles it into a templated email, sends it every Friday 4 PM. Clients get consistency. I get Friday afternoons back.

## What broke and what I learned

The Oracle instance went down once during an OS update and I lost four days of n8n execution logs. I now export workflow JSON to a private GitHub repo nightly via a cron job. That cost me an afternoon to build and has saved me twice.

The bigger lesson: free tiers have limits that bite when you are not looking. Google Apps Script has a 6-minute execution limit per run. I hit it once processing a large inbox. The fix was paginating the scan. n8n on 1 GB RAM cannot handle large binary files — I route those through rclone instead.

And free does not mean zero maintenance. I spend about 45 minutes a month updating n8n, checking logs, rotating credentials. That is the trade-off nobody mentions in "automate your life" tutorials.

## The numbers

- Time invested building: ~30 hours over three weekends
- Weekly time saved: ~12 hours (claimed), realistically ~9 after accounting for monitoring and fixes
- Monthly cost: $0
- Tools replaced: a $15/mo Zapier plan, a $10/mo backup tool, and roughly $40/mo of my sanity

## Should you do this?

If your time is worth more than $0 and your tasks are repetitive and rule-based, yes. If your workflows involve judgment calls, human nuance, or you need someone to blame when it breaks, buy a managed tool. The $0 price tag is real, but it buys you the job of being your own sysadmin. For me, that trade is worth it. Your mileage will vary — it always does.
