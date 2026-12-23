# Zero-cost automation

# The $0 Automation Stack: What Actually Works After Running It for Months

I used to pay for automation. Zapier at $20/month, a Make.com subscription at $9, plus a couple of smaller tools. It added up to roughly $45/month for workflows that mostly moved data between apps. One quarter I looked at the usage dashboard and realized I was paying for capacity I didn't use. That's when I rebuilt everything on free tiers and open source.

Here's what survived.

## The Tools

**Google Apps Script** is the workhorse. It's free with any Google account, runs on Google's servers, and handles about 70% of my automations. I use it for syncing form submissions to Sheets, sending reminder emails, and pulling data from APIs. The 6-minute execution limit per run is the main constraint, but for most data-moving tasks that's plenty.

**n8n self-hosted** replaced Make.com. I run it on a $0 Oracle Cloud free tier VM. It's node-based like Make, supports webhooks, and has 400+ integrations. The catch: you maintain it yourself. Updates, backups, uptime. That's the trade-off, and I'll come back to it.

**GitHub Actions** handles anything file-based or cron-based. Free for public repos, and private repos get 2,000 minutes/month free. I use it for scraping, report generation, and anything that needs a full Linux environment.

**Cron on a $0 VPS** for the odd jobs that don't fit neatly into the above. A basic script that checks an endpoint every 15 minutes and pings me on Telegram if something looks wrong.

## Three Workflows That Run Every Day

**1. Lead capture to CRM sync.** A Google Form collects inbound leads. Apps Script triggers on form submit, writes to a Sheet, then calls a webhook to n8n, which enriches the data (domain age, company size via free API tiers) and creates a record in my Notion database. Zero manual steps. Total build time: about 4 hours.

**2. Weekly report generation.** GitHub Actions runs a Python script every Monday morning. It pulls metrics from three sources (Google Analytics via API, Stripe via API, a custom endpoint), generates a markdown report, commits it to a repo, and sends me the diff. Total runtime: ~3 minutes. Cost: 0.

**3. Invoice follow-up.** Apps Script checks a Sheet of outstanding invoices every weekday. If an invoice is 7 days past due, it drafts a follow-up email in Gmail and leaves it in drafts for my review. It doesn't send automatically because I want a human in the loop for money conversations. This one saves me about 45 minutes per week.

## What I Gave Up

Honest trade-off: reliability ownership. When Zapier breaks, there's a status page and support. When my self-hosted n8n crashes at 2am, I'm the support team. I've had two outages in the past few months. One was a certificate renewal I forgot about. The other was a disk space issue on the VM.

The fix was boring: I set up Uptime Kuma (free, self-hosted) to monitor the endpoints and alert me on Telegram. Not perfect, but it catches issues within 5 minutes instead of days.

## The Real Cost

Time. Building these took roughly 20 hours total over a few weekends. That's the actual cost of $0 automation. If your time is worth more than the subscription, pay for the managed tool. For me, the automation work was also practice, so it doubled as skill building.

## What I'd Recommend Starting With

Don't boil the ocean. Pick one repetitive task that costs you 30+ minutes per week. Automate that single thing with Apps Script or a GitHub Action. Live with it for two weeks. If it holds, expand. If it's fragile, you've only invested an afternoon.

The free tiers are genuinely good now. The gap between paid and free has narrowed to the point where, for most solo operators, the paid tools are paying for convenience, not capability.

## Limitations

- Free API tiers have rate limits. I hit Google Sheets API limits once during a bulk migration. Added exponential backoff and it hasn't recurred.
- Self-hosted means you're on call. If you don't want that, use n8n Cloud's free tier (limited executions) or Make.com's free plan (1,000 ops/month).
- Apps Script has a 6-minute execution limit. For long-running tasks, break them into chunks or use GitHub Actions instead.

The honest summary: $0 automation works. It's just not $0 effort.
