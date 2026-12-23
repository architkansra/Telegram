# Zero-cost automation

# I Built a Full Automation Stack for $0/Month — Here's the Exact Setup

Three years ago I had a side project that ate four hours a week of copy-paste work. Exporting CSVs, renaming files, pinging a Slack channel, updating a spreadsheet. Nothing hard — just relentless. I refused to pay $30/month for Zapier or Make, so I went hunting for a zero-cost stack. What follows is the system I still run today, with the specific tools, limits, and one ugly trade-off nobody tells you about.

## The Four Layers I Actually Use

I think about zero-cost automation in four layers: triggers, logic, storage, and notifications. Every tool I picked maps to one of those.

**Layer 1 — Triggers: Google Apps Script (free, unlimited executions within quota)**

Most of my automations start inside Google Workspace because that's where my data already lives. Apps Script has a built-in time-driven trigger and can run on intervals down to every minute. I use it to watch a Google Sheet for new rows, parse a Gmail inbox for specific subjects, and hit external webhooks. The daily quota is roughly 6 minutes of compute per day for consumer accounts — that sounds tiny, but my scripts average 2-3 seconds per run, so I get roughly 120-180 runs daily before hitting the wall. For a solo project, that's plenty.

**Layer 2 — Logic: n8n self-hosted on Oracle Cloud's free tier**

This is the workhorse. Oracle offers always-free ARM compute (up to 4 OCPUs, 24GB RAM) and I run n8n on a single instance with Docker. Setup took me about 45 minutes: provision the VM, install Docker, pull the n8n image, configure a reverse proxy with Caddy for HTTPS. The n8n license is fair-code — free for self-hosted personal and internal use. I currently run 14 active workflows handling everything from lead enrichment to daily digest emails. Zero monthly cost except the domain, which I already owned.

**Layer 3 — Storage: Supabase free tier**

When I need a real database instead of a spreadsheet, I use Supabase. The free tier gives 500MB of Postgres, 1GB file storage, and 50,000 monthly active users. For an automation backend that's effectively unlimited. I store processed records, deduplication keys, and small log tables. The row-level security policies are genuinely useful even on free — I lock down tables so only my service role can write.

**Layer 4 — Notifications: Telegram Bot API**

No paid email sender. No Slack paid tier. I created a Telegram bot in three minutes via BotFather, grabbed the token, and now every alert, error, and daily summary lands in a private channel on my phone. The API has no rate limit practical for my volume (I send maybe 20-30 messages a day). It's instant, free, and the messages support markdown formatting.

## A Real Workflow End to End

Here's one that saves me about 90 minutes weekly: a new row appears in a Google Sheet (a lead form submission). Apps Script fires a webhook to n8n. n8n enriches the email via a free Hunter.io lookup (25 searches/month free), checks for duplicates against Supabase, writes a clean record, then posts a formatted card to Telegram with the lead's name, company, and a one-click reply link. Total cost: $0. The only thing I "pay" is the 20 minutes it took to build and the occasional debugging session.

## The Honest Trade-off

Here's what nobody mentions: **self-hosted n8n means you are the sysadmin.** Oracle patches the VM, you don't. Docker updates, you don't. n8n releases a breaking change in a minor version — and they do, twice in the last year I've run this — your workflow breaks at 2 AM and Telegram tells you about it. I've had two outages in 18 months, each about 30 minutes, both my fault for not pinning versions. The fix is simple and annoying: pin your Docker image tag, schedule a monthly 15-minute check, and keep a backup of your workflow JSON exports in a GitHub repo. That's the tax. If your time is worth more than ~$50/hour, just pay for Zapier and stop reading.

## What I'd Tell Someone Starting Today

Don't build all four layers at once. Start with Apps Script alone — it handles 60% of solo automation needs. Add n8n only when you need branching logic or external integrations Apps Script can't reach. Add Supabase only when a spreadsheet genuinely breaks. And always, always keep the escape hatch visible: every workflow should be exportable and replaceable with a manual process in under an hour. That discipline is what keeps zero-cost from becoming zero-reliability.
