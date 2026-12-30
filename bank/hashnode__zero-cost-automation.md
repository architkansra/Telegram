# Zero-cost automation

# Zero-Cost Automation: What I Run for $0/Month After Three Years of Tweaking

I used to think automation required a budget. SaaS subscriptions stacked up, Zapier zaps hit task limits, and every "free tier" quietly turned into $40/month. Over about three years I rebuilt my personal stack to run almost entirely on free tiers and self-hosted tools. It now handles email triage, social drafts, invoice reminders, and a handful of data syncs without a monthly bill. Here is exactly what that looks like, including the parts that bite.

## The constraint that shaped everything

The rule I set: no automation may cost money to keep running. One-time costs (a domain, a used mini PC) are allowed. Recurring subscriptions are not. That single rule forced me to prefer tools where the free tier is genuinely sufficient, or where I can self-host on hardware I already own.

The second rule: every flow must be reconstructable from a backup. If a service vanishes, I should be able to rebuild the logic in an afternoon. That rule is why I avoid proprietary no-code builders for anything critical.

## The stack

**n8n self-hosted** on a $40 used mini PC running Docker. This is the backbone. n8n is open-source workflow automation with a visual editor similar to Zapier, but self-hosted the free tier is unlimited. I run it behind a free Cloudflare tunnel so webhooks reach it without a public IP. Total recurring cost: electricity, roughly a few dollars a month I was already paying.

**GitHub Actions** for anything cron-like. Free for public repos, and generous minutes for private ones. I use it for a daily script that pulls a CSV from an email attachment, cleans it with a short Python script, and commits the cleaned version to a repo. No server to maintain.

**Make (formerly Integromat)** free tier for the one flow I could not migrate to n8n because of a connector Make has and n8n lacks. Free tier gives 1,000 operations per month. I keep this flow small and audit it monthly.

**IFTTT** free tier for two applets: one appends starred Gmail messages to a Google Sheet, one saves new RSS items to Pocket. Three applets is the free limit. I stay under it deliberately.

**Google Apps Script** for Gmail and Sheets logic. Free, runs on Google's infra, and survives because it lives inside the workspace I already use. I have a script that labels invoices and another that drafts reminder emails.

**cron on the mini PC** for plain shell tasks: rsync backups, clearing temp files, pinging a healthcheck.

## A concrete flow: invoice reminders

1. A vendor invoice arrives in Gmail with "invoice" in the subject.
2. Google Apps Script labels it `invoice-pending` and writes a row to a Sheet: vendor, amount, due date parsed from the body.
3. n8n polls that Sheet every morning. If due date is within 3 days and status is unpaid, it sends me a Telegram message with the vendor and amount.
4. If unpaid after due date, n8n creates a draft reminder email in Gmail for me to send manually.
5. When I mark the row paid, n8n moves the thread to `invoice-paid`.

No step costs money. The only manual part is sending the reminder, which I want manual because tone matters.

## What I gave up

Honest limitation: zero-cost automation is slower to build and more fragile to maintain. Self-hosted n8n means I am the on-call engineer. When an update breaks a node, I fix it. When the mini PC reboots, flows pause until it comes back. Make and IFTTT free tiers have operation caps that force me to think about volume, which sometimes means a flow runs twice daily instead of every five minutes. And I have no support ticket to open when something breaks at 2am.

There is also a compounding risk: several of these free tiers have changed limits before and will again. I treat each flow as disposable. Every flow is documented in a single markdown file in a git repo, with the JSON export of the n8n workflow attached. Rebuilding any one flow takes under an hour.

## If you are starting from zero

Pick one painful manual task. Automate just that. Do not build a "system." Use the free tier of whatever tool you already have an account with. Write down the steps in plain language before touching a tool. Move to self-hosting only after you have three or four flows that justify the maintenance.

The goal is not to automate everything. It is to remove the tasks you resent doing, for free, and to know exactly what breaks when it breaks.
