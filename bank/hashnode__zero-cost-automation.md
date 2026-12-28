# Zero-cost automation

# Zero-Cost Automation: The Stack I Actually Run for Free

I spent an embarrassing amount of money on Zapier before I admitted that 90% of what I was paying for could be replaced by free tiers and a single VPS I already had. This is the honest write-up of the automation stack I run now, what it costs (nothing, in cash), and the one trade-off I genuinely dislike.

## The Rule I Set for Myself

No paid automation tool unless a free tier literally cannot do the job. "Cannot" means a hard technical limit, not "I'd have to write 20 lines of Python." Writing 20 lines of Python is free. Paying $29/month to avoid it is not.

## The Actual Stack

**Google Apps Script** — for anything touching Google Sheets, Gmail, or Drive. I have a script that runs every morning, pulls new rows from a form, and sends a templated email. Total lines: about 40. Cost: zero. Runs on Google's infrastructure. The only annoyance is the 6-minute execution limit, which has never bitten me.

**GitHub Actions** — for scheduled jobs and anything that needs a real runtime. Free tier gives 2000 minutes/month for private repos, unlimited for public. I run a Python script weekly that scrapes a few pages, dedupes against a CSV, and commits the result back to the repo. The CSV lives in the repo itself. No database. No hosting. The repo *is* the database.

**n8n (self-hosted)** — the heavy lifter. I run it in a Docker container on a $5/month VPS I already pay for anyway. That $5 is for other things; n8n piggybacks. It handles webhook-triggered flows: form submissions, payment notifications, routing to Slack channels. The UI is clunky but functional.

**Make (free tier)** — 1,000 operations/month. I use it only for the integrations n8n doesn't have built-in. Specifically, one scenario that posts to a particular social platform's API. When I hit the 1,000 limit mid-month, the scenario just pauses. I've learned to check on the 25th.

**cron on the VPS** — for the scripts that don't belong anywhere else. A bash script pulls a backup, tarballs it, and pushes to a private bucket. Five lines.

## A Concrete Example: Lead Routing

Here's the flow that saves me the most time, end to end.

1. Someone fills out a contact form (Formspree, free tier).
2. Formspree sends a webhook to n8n.
3. n8n checks the email domain against a blocklist I keep in a Google Sheet (via the Google Sheets node).
4. If blocked, it logs to a "rejected" sheet and stops.
5. If allowed, it creates a row in my main tracker sheet, sends me a Slack message with the details, and adds the person to a mailing list via the Mailchimp API.
6. n8n also fires a delayed webhook (30 minutes later) that sends a follow-up "did you mean to contact us?" only if I haven't replied.

Total monthly cost of this flow: $0. It runs maybe 80 times a month. n8n self-hosted handles it without breaking a sweat. The 30-minute delay is just a Wait node. No queueing service. No Redis. Just n8n's internal scheduler.

## The Numbers

- Forms processed: ~80/month
- Emails sent via Apps Script: ~120/month
- GitHub Actions minutes used: ~40/month out of 2000
- Make operations: ~600/month out of 1000
- n8n scenarios: 7 active
- Time spent maintaining all of this: roughly 2 hours per month, mostly when an API changes its auth flow

## What I Gave Up

Zapier's UX is better. Genuinely. Building a flow in Zapier takes half the time of building it in n8n. The branching logic is cleaner, the error handling is more visible, and the logs are readable by humans. n8n's error messages sometimes look like stack traces from a different dimension.

I also gave up reliability in one specific sense: when n8n goes down, nothing runs, and I find out because a form submission sits unanswered. Zapier has a status page and retry logic that just works. With n8n, I had to build my own: a healthcheck cron that pings a URL every 5 minutes and Slacks me if it fails. That's another 10 lines of bash and a free UptimeRobot monitor. It works, but I'm maintaining infrastructure now, not just flows.

## The One Trade-Off I Actually Dislike

Debugging. When a flow breaks in a paid tool, there's usually a "replay this failed run" button. In n8n, replaying means re-triggering the webhook manually, which means either waiting for a real event or constructing a fake payload. I keep a folder of sample JSON payloads for exactly this reason. It's not elegant. It works.

## What I'd Tell Someone Starting Out

Pick one tool and learn it deeply before adding a second. I started with three tools simultaneously and spent more time context-switching than building. Start with Google Apps Script if your life is in Google Workspace. Start with GitHub Actions if you already write Python. Start with n8n if you want a visual builder and don't mind Docker.

The biggest trap in zero-cost automation is the word "free." Free tools cost time. Paid tools cost money. The honest comparison isn't price, it's which currency you have more of this month. For me, right now, it's time. So I write the 20 lines of Python.

## Closing

I'm not anti-paid. I pay for things that earn their keep. But automation specifically has a strange property: the work
