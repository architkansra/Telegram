# Zero-cost automation

# Building Zero-Cost Automations That Actually Run

I started automating because I was tired of copying rows between spreadsheets by hand. The catch: almost every automation tool asked for a credit card before I could save ten minutes a week. I learned to build workflows that cost exactly zero dollars and keep running without a subscription trap.

Here is the system I use, the tools I trust, and one honest trade-off you should know before you start.

## The zero-cost rule

I follow one rule: never enter a credit card for a "free trial." If a tool requires payment details to start, I skip it. I only use two categories of software:

1. Tools with a permanent free tier that does not expire.
2. Open-source software I can host myself on hardware I already own.

That keeps the bill at zero indefinitely, not just for the first month.

## My zero-cost stack

These are the tools I actually use, with their concrete free limits:

- **GitHub Actions**: 2,000 free minutes per month for public repositories. Enough to run scheduled checks, scrape pages, or move files on a cron schedule.
- **Google Apps Script**: Free with a Google account. It can read and write Google Sheets, send Gmail, and run time-driven triggers without a server.
- **n8n**: Self-hosted. I run it on an old laptop connected to my home network. The visual workflow builder connects HTTP requests, emails, and databases without writing glue code.
- **Python + cron**: If I have a machine that stays on, I write a Python script and let the system cron handle the schedule. No cloud required.

## A concrete automation: page-change monitor

I use this to watch a pricing page and get an email when the content changes. It runs entirely on Google Apps Script.

1. Go to script.google.com and create a new project.
2. Paste a script that fetches the target URL, computes an MD5 hash of the HTML, and compares it to a value stored in a Google Sheet.
3. If the hash differs, the script updates the sheet and sends an email through GmailApp.
4. Open the Triggers menu and add a time-driven trigger. I set mine to run once every six hours.

The whole setup took about forty minutes. It has run for months without me touching it, and it has never cost a cent.

## Scaling without spending

When I need more than Google Apps Script can handle, I move the logic to GitHub Actions. I create a repository, add a Python script, and create a workflow file in `.github/workflows/`. A `schedule` event with cron syntax runs the job on GitHub's servers. I use the repository itself as a small database by committing a JSON file with the latest state.

This works well for:
- Downloading a daily report and saving it to cloud storage.
- Checking an API and posting a message to a free webhook.
- Renaming and organizing files in a repository on a weekly schedule.

## The honest limitation

Zero-cost automation is not free in time. The free tiers have stricter limits, and self-hosted tools break when your home internet goes down or your laptop updates overnight. I spend roughly one hour every few weeks fixing failed triggers, expired tokens, or scripts that stopped working because a website changed its HTML structure. You trade money for maintenance.

## When to stop automating

I only automate a task if I do it at least once a week and it takes more than five minutes. If a task happens once a month, doing it by hand is usually cheaper than debugging an automation at 11 p.m.

Start with one repetitive task. Pick a free tool. Build it, break it, fix it, and let it run.
