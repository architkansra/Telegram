# Zero-cost automation

# Zero-Cost Automation: How I Run Real Workflows for Exactly $0 a Month

I used to think automation meant paying Zapier $50 a month or renting a VPS. Turns out most of what I actually need — moving data between apps, sending notifications, scraping on a schedule — fits inside free tiers if I'm willing to stitch them together myself.

Here's the stack I run at zero cost, the one workflow that proves it works, and the honest catch.

## The stack

- **n8n (self-hosted)** — unlimited workflows, unlimited executions. I run it on a free Oracle Cloud Always Free instance (4 OCPUs, 24GB RAM). That's not a typo; the Always Free tier is genuinely generous.
- **Google Apps Script** — for anything living inside Google Workspace (Gmail filters, Sheet triggers, Calendar events). Free, runs on Google's infrastructure, 6-minute execution limit per run.
- **GitHub Actions** — cron jobs and scrapers. 2,000 free minutes a month on private repos, unlimited on public ones. I use it for Python scripts that hit APIs on a schedule.
- **Make (free tier)** — 1,000 operations a month. I keep this as a fallback for integrations n8n doesn't have natively (some niche SaaS connectors).
- **Webhook.site / requestbin** — debugging only, never production.

That's it. No Zapier, no paid VPS, no IFTTT (their free tier got gutted).

##
