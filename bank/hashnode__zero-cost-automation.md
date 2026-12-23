# Zero-cost automation

# Zero-Cost Automation: How I Wired Up My Entire Workflow for $0

I run a one-person operation, and for the first two years I paid for automation I never actually used. Zapier's $20/month plan, a Make.com subscription, a scheduling tool — all of it sat half-configured while I did the work by hand anyway. Eventually I cancelled everything and rebuilt the same flows using only free tiers and self-hosted tools. The result handles roughly 90% of what the paid stack did, and the monthly bill is zero.

Here is exactly how I did it, with the tools, limits, and one trade-off I still live with.

## The Stack I Actually Use

Four tools do almost all the work:

- **Google Apps Script** — runs inside my Google Workspace account. Free, no separate login, and it can read and write Sheets, Gmail, Calendar, and Drive. I use it for anything that touches email or spreadsheets.
- **n8n (self-hosted)** — open-source workflow automation. I run it on a free Oracle Cloud Always Free tier VM (1 OCPU, 1 GB RAM, which is enough for low-volume flows). This replaced Zapier for multi-step logic.
- **GitHub Actions** — the free tier gives 2,000 minutes per month on Linux runners. I use it for scheduled jobs: scraping, report generation, nightly syncs.
- **Python + cron** — for anything too custom for the above. Runs on the same Oracle VM.

That's the whole stack. Nothing else.

## Flow 1: Lead Capture (Form → Sheet → Email)

A prospect fills out a Tally form. Tally's free tier sends a webhook. n8n receives it, appends a row to a Google Sheet via the Google Sheets node, then sends me a Slack message through a webhook (Slack's free tier allows incoming webhooks). Total time to build: about 45 minutes. Cost: zero.

The trick that makes this reliable is idempotency. I include the form submission ID as a column in the sheet and check for duplicates before inserting. Webhooks can fire twice; this has saved me from double entries more than once.

## Flow 2: Weekly Report (Scheduled)

Every Monday morning I want a summary of leads, conversions, and revenue in my inbox. I wrote a 60-line Python script that queries the sheet via the Google Sheets API, computes the numbers, and emails me using Gmail's SMTP with an app password. GitHub Actions runs it on a cron schedule: `0 8 * * 1`. The script lives in a private repo. No server to maintain, no container to keep alive.

The honest limitation here: GitHub Actions cron can be delayed by up to 15 minutes during high load, and occasionally a run is skipped entirely if the queue is full. For a weekly report that is fine. For something time-critical, it would not be.

## Flow 3: Inbox Triage

I get a lot of repetitive email. I wrote a Google Apps Script that runs every 15 minutes via its built-in trigger system. It scans for messages matching patterns — invoices, client approvals, support requests — and applies labels, moves them to folders, and drafts replies for the ones I answer most often. I review the drafts, tweak, and send. This alone saves me about three hours a week.

## The One Trade-Off

Free stacks shift cost from money to attention. Paid tools have support teams, uptime SLAs, and polished UIs. My setup has none of that. When n8n breaks at 2 AM, I am the on-call engineer. When Oracle reclaims an idle VM (it happens if CPU stays below 20% for too long), I have to restart it. When GitHub Actions changes its runner image, a script that worked yesterday fails today.

I accepted this trade-off because my time is cheaper than the subscription when the flows are simple. If I were running a client-facing product with 99.9% uptime requirements, I would pay for managed tooling. For internal operations, the free stack wins.

## If You Want to Start Today

Pick one flow. Just one. The mistake I made was automating everything at once and ending up with a fragile mess nobody (including me) could debug. Start with the task you do most often that is purely mechanical — copying data between two places, sending a templated email, filing a document. Build it with Google Apps Script or a single n8n workflow. Run it for two weeks. Only then add the next one.

The goal is not to eliminate work. It is to eliminate the work that does not need a human, and to do it without a bill that arrives every month whether you use the tool or not.
