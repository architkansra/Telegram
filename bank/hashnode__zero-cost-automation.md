# Zero-cost automation

# Zero-Cost Automation: How I Run My Workflows on Free Tools Alone

I run a one-person operation with a tight budget, so every automation I built had to cost exactly zero dollars at the start. Over time I learned that free tiers are genuinely enough for a surprising amount of real work — but only if you design around their limits instead of fighting them.

## The stack I actually use

- **Make** — free tier gives 1,000 operations per month. I use it for lightweight, multi-step flows.
- **Zapier** — free tier gives 100 tasks per month with single-step Zaps. I reserve it for one-off triggers, not chains.
- **n8n** — self-hosted on a free Oracle Cloud instance. Unlimited executions, but I pay in maintenance time.
- **Google Apps Script** — runs on triggers I set in Sheets, Docs, or Gmail. No task cap, just a 6-minute execution limit per run.
- **GitHub Actions** — 2,000 free minutes per month on private repos, unlimited on public ones. I use it for scheduled jobs and scraping.
- **IFTTT** — free tier covers simple applets like "new RSS item → save to Pocket."

## A concrete pipeline: inbound lead to task

Here is a flow I run daily that touches four free tools and costs nothing:

1. A form submission lands in Google Sheets via the native form integration.
2. A Google Apps Script trigger fires on new row, parses the email, and POSTs a JSON payload to a Make webhook.
3. Make checks the sender domain against a list in a second Sheet tab. If it matches, Make creates a card in Trello using the free Trello account tier.
4. Make then sends a Slack message to a channel using Slack's free Incoming Webhooks.
5. If the domain is unknown, Make logs the row to a "review" tab and emails me via Gmail's free SMTP.

Total per run: 4 operations in Make, well under the 1,000/month cap even at 10 leads a day.

## Where I put the heavy lifting

Anything that needs more than 1,000 monthly operations goes to n8n on the free Oracle instance. I keep n8n for batch work — nightly CSV exports, scheduled API syncs, retry queues — and reserve Make/Zapier for user-facing triggers where latency matters. GitHub Actions handles the truly dumb scheduled stuff: pinging an endpoint every 15 minutes, pulling a RSS feed, committing results to a repo.

## The honest limitation

Free automation is brittle in one specific way: **each tool is its own silo with its own cap, and the moment one changes a pricing tier or rate limit, the whole chain wobbles.** I have had a Zapier trigger silently stop firing because a "premium app" moved behind a paywall, and a Make scenario paused mid-month because I blew through operations during a launch spike. The trade-off is that I spend roughly two hours a month auditing and patching these flows — time I would not spend if I paid for a single unified platform. For my volume that trade still favors free, but I would not recommend this stack to anyone whose downtime costs real money.

## Practical rules I follow

- Keep each tool doing one job. Mixing logic across three platforms makes debugging painful.
- Log every execution to a Sheet row with timestamp and status. When something breaks, the log is the only evidence.
- Design flows to fail gracefully: if a step errors, write to a "dead letter" tab instead of retrying forever.
- Re-audit caps at the start of each month before a launch or campaign.
- Move a flow to paid only when its monthly cost in lost time exceeds the subscription price.

Zero-cost automation is not free in effort, but it is free in cash — and for a solo operator, that is usually the right trade.
