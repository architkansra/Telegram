# Zero-cost automation

# Zero-Cost Automation: The Stack I Actually Use When the Budget Is Zero

I spent my first two years automating everything with paid tools and convinced myself the subscriptions were justified. Then a client cut my budget to exactly nothing and I had to rebuild every workflow from scratch. What surprised me was not how much broke, but how little I actually needed to spend.

Here is the stack I landed on after roughly six months of rebuilding, testing, and occasionally swearing at cron syntax.

## The core rule I follow

Before picking a tool, I ask one question: can this be done with something I already have running? If yes, I do not add anything new. New tools mean new failure modes, new logins to lose, and new free-tier limits to hit. The cheapest automation is the one that reuses infrastructure you already maintain.

## Layer 1: The scheduler I already have

Every machine I touch has `cron` or Windows Task Scheduler. I use cron for anything that runs on a fixed cadence and does not need external triggers.

A concrete example: I scrape a list of public job boards once a day and append new postings to a CSV. The script is forty lines of Python using `requests` and `BeautifulSoup`. The cron line is:

```
0 6 * * * /usr/bin/python3 /home/me/scripts/fetch_jobs.py >> /home/me/logs/jobs.log 2>&1
```

Cost: zero. Reliability: higher than most SaaS schedulers I have used, because there is no vendor in the path. The trade-off is that I now own the failure. If the machine reboots or the network hiccups, the job does not run and nobody emails me. I handle that with a simple heartbeat: the script touches a file at the end, and a second cron job checks the file's mtime and sends me a Telegram message if it is older than twenty-six hours.

## Layer 2: Google Apps Script for anything touching Google

I used to pay for Zapier to move data between Sheets, Gmail, and Drive. Then I realized Apps Script is free and runs on Google's infrastructure.

One workflow I still use: a form submission triggers a script that parses the response, writes a row to a sheet, sends a formatted email to a specific person, and creates a Drive folder. The entire thing is about sixty lines of JavaScript. The trigger is set to "On form submit" and the execution log is visible in the Apps Script dashboard.

Limits worth knowing: consumer accounts get six minutes of execution time per trigger and a daily quota of twenty thousand URL fetches. I have hit the six-minute wall exactly once, on a script that was doing something I should have batched differently. The fix took ten minutes and cost nothing.

## Layer 3: n8n self-hosted for the glue work

When I need visual workflows connecting multiple services, I run n8n on a small VPS I already pay for for other reasons. Self-hosted n8n is free; I only pay for the server, which I was paying for anyway.

The workflows I keep there are the ones with branching logic that would be painful in code: "if the invoice amount is over X and the client tag is Y, route to Slack channel A, otherwise channel B, and log both to Postgres." n8n handles the OAuth flows for Google, Stripe, and Slack once, then I do not touch them.

Honest note: self-hosted n8n is not free in the way cron is free. It is free in license cost only. I spend maybe two hours a month keeping it updated and checking that the Postgres volume did not fill. If I did not already have that VPS, I would not spin one up just for this.

## Layer 4: Make (Integromat) free tier for the edge cases

I keep one free Make account for the integrations I cannot replicate easily. Make's free tier gives one thousand operations per month. I use it for exactly two scenarios: receiving webhooks from services that do not let me control the payload, and one multi-step scenario that talks to an API with OAuth I have not figured out in n8n yet.

When the operation count gets close to the limit, I move that scenario into n8n or a script. The free tier is a staging ground, not a home.

## The boring part that actually matters

The thing that made zero-cost automation sustainable was not the tools. It was logging. Every script writes a line to a log file with a timestamp and a status. Every Apps Script run shows up in the dashboard. n8n has execution history. Make has run history.

When something breaks, I do not want to discover it three weeks later. I want a log line that says "job failed: timeout after 30s" and a Telegram ping. The alerting layer costs nothing: a free Telegram bot and a webhook URL.

## What I would not do again

I would not build zero-cost automation for a client deliverable without a maintenance agreement. Free stacks are free for the builder and expensive for the person who has to keep them alive. I now charge a small monthly for monitoring, or I hand over the scripts with documentation and let them own the uptime. The code is free; the reliability is not.

## The honest limitation

The biggest trade-off in a zero-cost stack is time. I spend more hours per month maintaining free workflows than I would spend configuring the same workflows in a paid tool with better observability. For my own projects that trade-off is worth it. For anything revenue-critical, I now default to paying for the boring managed version and treat the saved hours as the real cost saving.

If you are starting from nothing, start with cron and a script. Add Apps Script when Google is involved. Add n8n only when the logic gets visual. Add Make only when you are stuck. That order has saved me more money than any single tool.
