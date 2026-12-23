# Zero-cost automation

# I Run Six Automations for $0/Month. Here Is the Exact Stack.

People ask how I keep my content pipeline moving without spending on tooling. The honest answer is that I pay for exactly zero automation software, and I have not needed to change that in over two years. The catch is that "zero cost" is not "zero effort." Every free tier has a wall, and most of those walls are invisible until you hit them at 2 a.m.

This is the stack I actually use, what each piece does, and where each one breaks.

## The Rule I Follow

Free automation tools are not worse than paid ones. They are just metered differently. Zapier charges per task. Make charges per operation. IFTTT charges per applet. The trick is to route high-volume, low-value tasks through free native integrations, and save the flexible middleware for the three or four flows where I actually need logic.

I cap myself at 100 automation runs per day across everything. If a flow would exceed that, I either batch it or I build it in code.

## Layer 1: Google Apps Script (the workhorse)

Google Sheets plus Apps Script handles roughly 60% of my automation. It is free, it runs on Google's servers, and it has a trigger system that most people ignore.

What I use it for:
- A daily script that pulls my RSS feeds into a tab, deduplicates by URL, and writes the new ones to a "to triage" sheet.
- A weekly script that takes approved topics from that sheet and creates draft documents in a specific Drive folder, named with a slug and date.
- A form-response handler that takes newsletter signups, validates the email format, and appends clean rows to a subscriber sheet.

The limits that matter: Apps Script has a 6-minute execution cap per run, a 20,000 email quota per day (rarely relevant), and a 100 MB payload limit on URL fetches. If a script runs longer than six minutes it dies silently unless you wrap it in try/catch and log to a sheet. I learned that the hard way during a feed run that ingested 800 items.

My fix was chunking. I store a cursor in PropertiesService, process 50 items per run, and schedule the trigger every 10 minutes. That keeps each execution under 30 seconds.

## Layer 2: GitHub Actions (the scheduler I trust)

I needed a cron that runs at exact times, in a specific timezone, and GitHub Actions gives me that for free on public repos and with a generous allowance on private ones.

My setup: a single workflow file with four scheduled jobs.

```yaml
on:
  schedule:
    - cron: '0 6 * * *'   # morning backup
    - cron: '0 14 * * 1'  # weekly digest build
    - cron: '30 18 * * *' # evening stat pull
    - cron: '0 0 * * 0'   # weekly cleanup
```

Each job runs a Python script from the repo. The scripts do things like pull stats from three APIs, write a markdown summary, and commit it back to the repo. Because everything lives in Git, I have a full audit trail of every automated run, which is more than I can say for most SaaS dashboards.

The limit: 2,000 free minutes per month on private repos. My four jobs use about 180 minutes total. If I ever added a fifth heavy job, I would move it to Apps Script or split it across days.

One gotcha: GitHub disables scheduled workflows on repos with no commits in 60 days. I solved this with a trivial commit bot that touches a file weekly. Ugly, but it works.

## Layer 3: n8n self-hosted on a free VM

For flows that need real logic (branches, retries, transformations), I run n8n on a free-tier virtual machine. I use Oracle Cloud's Always Free tier, which gives two small VMs with 1 GB RAM each. n8n runs comfortably on one of them behind a reverse proxy.

My n8n instance handles four flows:
1. New bookmark from Raindrop → enrich with Open Graph metadata → append to a reading list sheet.
2. New row in a "published" sheet → post to three social channels with slightly different copy per channel.
3. Inbound email from a specific alias → parse subject line → route to the correct project folder in Drive.
4. Weekly: aggregate analytics from four sources → send me a single digest email.

The honest trade-off: self-hosting means I am the sysadmin. When n8n updates and breaks a node, that is my problem. I pin to a specific version and update quarterly, not continuously. I also run a weekly backup of the n8n database to a separate bucket. Twice I have restored from backup after a bad update. Both times I was grateful for the discipline.

## Layer 4: Native integrations I never replaced

Some automations are just settings, not tools. These cost nothing and need no maintenance:
- Stripe → email receipts (built in).
- Substack → RSS feed (built in).
- GitHub → email notifications on failed workflows (built in).
- Calendly → Google Calendar (built in).

Every native integration I can use, I use. They do not count against any quota, and they rarely break because the vendor owns both ends.

## What I deliberately do not automate

This matters as much as the stack. I do not automate replies to humans, I do not automate publishing without a manual review step, and I do not automate anything that spends money. The first two are judgment calls. The third is a hard rule: no automation touches a billing endpoint, ever. I have seen a runaway loop burn through a Stripe balance in a weekend. The automation was "working as designed." That is the problem.

## The honest limitation

Zero-cost automation has a hidden tax: time. My stack takes roughly four hours per month to maintain. Checking logs, bumping versions, re-authenticating expired OAuth tokens, rewriting a script when an API changes its response shape. That is four hours I am not writing or shipping.

Paid tools buy you that time back. If your time is worth more than about $25/hour, a $30/month automation SaaS probably pays for itself
