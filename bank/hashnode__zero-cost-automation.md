# Zero-cost automation

# Zero-Cost Automation: The Stack I Actually Use

I stopped paying for automation when my monthly SaaS bills started eating the margin I was trying to build. Now I run everything on free tiers, open-source software, and hardware I already own. It is not seamless, but it costs $0 per month and it runs without me touching it.

## The tools I rely on

**GitHub Actions** — I use it for scheduled jobs and CI-style triggers. Free accounts get a monthly minute allowance that covers my personal workflows. I write YAML files that check a website for changes, pull data from an API, and push results to a repository.

**n8n** — Self-hosted on an old laptop running Docker. It connects services without per-task pricing. I use it to move rows from a Google Sheet to a Notion database and to send myself a Slack message when a price drops below a threshold.

**Google Apps Script** — Runs in the browser with no server to manage. I use time-driven triggers to email a spreadsheet snapshot every morning and to copy form responses into a logging sheet.

**Discord webhooks** — Free incoming webhooks deliver alerts to a private server. I route build failures, uptime checks, and inventory alerts there instead of paying for a monitoring dashboard.

**Oracle Cloud Always Free** — An ARM instance with enough RAM to run n8n and a few Python scripts 24/7. If you do not have an old laptop, this is the closest thing to free infrastructure I have found.

## A concrete automation I run

Every Monday at 09:00, a GitHub Action triggers a Python script. The script hits a public JSON endpoint, parses three fields, and compares them to the previous commit. If any value changed, it commits the new JSON, triggers an n8n webhook, and n8n posts a message to my Discord channel. The whole chain costs nothing. The only manual step is reviewing the diff once a week to make sure the API did not change its schema.

Numbers I track:
- GitHub Actions: roughly 2,000 free minutes per month on the free plan
- SendGrid free tier: 100 emails per day, which covers my alert volume
- n8n self-hosted: zero per-execution fees, limited only by the host's RAM and CPU
- Google Apps Script: daily time-driven triggers without a credit card

## The honest limitation

The trade-off is time. A paid tool like Zapier or Make would let me build the Monday workflow in a visual editor in twenty minutes. Doing it free cost me an afternoon of writing YAML, debugging API authentication, and fixing a cron expression that fired an hour early. You are trading money for your own debugging hours.

If your time is worth more than the subscription cost, zero-cost automation is expensive. If you have a quiet weekend and a spare machine, it is worth it.
