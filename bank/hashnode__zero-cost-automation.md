# Zero-cost automation

# Zero-Cost Automation: The Stack I Run for $0 a Month

When I started automating my own work, I had no budget for it. So I built everything out of free tiers, open-source tools, and a handful of scripts. The surprising part: most of it still runs without a monthly bill. This is the exact stack, the limits I hit, and the one trade-off I would not repeat.

## What "zero-cost" actually means

It does not mean zero effort. Every free tier has a ceiling, and every ceiling becomes a cron job you have to babysit. Zero-cost automation is really a trade: you pay with attention instead of money. If you are willing to spend an afternoon on setup and an hour a month on maintenance, you can automate a surprising amount of real work.

## The stack

| Layer | Tool | Hard limit I work within |
|---|---|---|
| Triggers / scheduling | GitHub Actions | 2,000 minutes/month on private repos; unlimited on public |
| Glue logic | Google Apps Script | 6 minutes per execution |
| Workflow UI | n8n (self-hosted) | Depends on the host; I run it on an Oracle Cloud Always Free VM (2 ARM cores, 12 GB RAM, 200 GB storage) |
| No-code glue | Make (free tier) | 1,000 operations/month |
| Database | Google Sheets | ~5,000,000 cells per file; fine for small ledgers |
| Notifications | Telegram Bot API | Free, no practical cap for personal use |
| Cron pings | cron-job.org | Free; I use it as a backup trigger |

Nothing in this list requires a credit card. That was my rule when I started, and I have kept it.

## Automation 1: Form submission to a tracked lead

This is the one I would build first if I started over. It replaces a manual copy-paste loop that used to eat 20 minutes a day.

1. A Tally or Google Form collects a name, email, and one-line request.
2. A Google Apps Script `onFormSubmit` trigger fires. It writes a row to a "Leads" sheet with a timestamp, source, and a status column defaulting to `new`.
3. The same script calls the Telegram Bot API with a short message: who, what, and a link to the row.
4. A second Apps Script runs every morning via a time-based trigger. It scans for rows where `status = new` and older than 24 hours, and sends a single digest message instead of one ping per lead.

The 6-minute execution cap is the binding constraint here. If your form gets hundreds of submissions in a burst, split the work: write fast in the trigger, do the slow stuff (enrichment, API calls) in the daily batch. I learned that the hard way after one trigger silently failed at 400 submissions.

## Automation 2: Weekly content repurposing

I publish in one place and want excerpts elsewhere. The pipeline:

1. GitHub Actions runs a scheduled workflow every Sunday. It fetches my latest published post as Markdown from my CMS export.
2. A Python step splits it into a 280-character excerpt, a short summary, and a "thread" of 3-5 bullets.
3. Each piece is pushed to a "Queue" sheet in Google Sheets, one row per item, with a `scheduled_for` date column.
4. A daily Apps Script reads rows where `scheduled
