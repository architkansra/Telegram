# Zero-cost automation

# How I Run a Side Business on $0 a Month in Automation Tools

I run a small content-and-leads business on the side, and for a long stretch of it I refused to pay for automation. Not because I'm cheap, but because I wanted to know exactly which steps in my workflow actually earned their keep before I gave any of them a subscription. What I learned is that "zero-cost automation" is real, but it has a shape to it. It works brilliantly in some places and falls apart in others. This is what the setup actually looks like after a year of trial and error.

## What "Zero Cost" Really Means

First, a clarification that saves people a lot of frustration. Zero-cost automation does not mean zero cost. It means zero dollars spent on software. The real currencies being spent are time, attention, and tolerance for jank. A free tool that takes three hours a week to babysit is not free. Keep that in mind when reading any list of "free alternatives."

The second clarification: most "free" tiers are free because they are marketing funnels. You are the lead. That's fine as long as you treat the relationship as transactional and have an exit plan.

## The Stack I Actually Use

Here is the concrete set of tools that has carried the whole operation. None of these require a credit card to start.

**n8n, self-hosted.** This is the backbone. It is an open-source workflow tool you run on your own machine or a free server. I run it on a spare laptop in my office behind a Cloudflare tunnel. The community edition is genuinely free with no operation limits. The trade-off is that you are the sysadmin: updates, backups, and the occasional 3 a.m. "why did this stop firing" moment are yours.

**GitHub Actions.** For anything scheduled and stateless. Free minutes on private repos, unlimited on public ones. I use it for nightly scraping of public data, weekly report generation, and a cron that emails me a digest. The trick is keeping jobs under the minute cap and never storing secrets in the workflow file.

**Make.com free tier.** 1,000 operations per month. I use this only for the handful of integrations where n8n would require writing custom code I don't want to maintain. It is the "glue I don't want to think about" layer.

**Google Sheets as a database.** Controversial, but for a side business with a few thousand rows it is genuinely fine. It is a database that comes with a UI, version history, and an API. I treat each tab as a table and use `QUERY()` formulas as my views.

**Telegram bots.** Free, instant, and the API is trivial. Every alert in my system lands in a private Telegram channel. I have yet to find a notification system that beats it for speed per dollar.

**Cloudflare Workers free tier.** 100,000 requests per day. I use one worker as a webhook receiver that validates signatures and forwards payloads to n8n. That keeps my home server off the public internet.

## A Real Workflow, Step by Step

Here is one flow that runs every day and has never cost me a cent. It takes a form submission and turns it into a qualified lead entry.

1. A prospect fills out a form on my site. The form POSTs to a Cloudflare Worker.
2. The Worker checks a honeypot field and a simple rate limit, then forwards the payload to n8n via a signed webhook.
3. n8n normalizes the fields, looks up the company domain in a cached sheet of enrichment data, and scores the lead with a small rule set: has budget signal, has timeline, has company size above a threshold.
4. If the score crosses the line, n8n creates a row in the "Hot Leads" tab of my Google Sheet, sends me a Telegram message with a one-line summary, and drafts a reply email in my Gmail drafts folder for me to review and send.
5. If the score is below the line, it goes to a "Nurture" tab and gets added to a weekly digest email.

The whole thing is maybe 40 nodes in n8n. It runs hundreds of times a month. The only manual step is pressing send on the drafted email, which is deliberate. I want a human in the loop on outreach because a bad automated email costs more than the time saved.

## Where Free Breaks Down

Here is the honest part. Free automation has three failure modes, and I have hit all of them.

**Caps that bite at the worst time.** Make.com's 1,000 operations sounds generous until a loop in a workflow burns through 400 of them in an afternoon because you forgot to add a filter. I now check operation usage weekly. It takes two minutes and has saved me from hitting
