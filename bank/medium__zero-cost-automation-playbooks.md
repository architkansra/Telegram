# Zero-cost automation playbooks

# Zero-Cost Automation Playbooks: How I Built 12 Working Workflows Without Paying for a Single Tool

I used to think automation required a budget. Then I looked at my browser bookmarks folder and realized I had already been running a half-dozen automations for months using nothing but free tiers. The total monthly cost was zero. The total monthly value was roughly twenty hours of manual work I no longer do.

This is the playbook system I use, the tools I lean on, and the three automations I recommend anyone build first.

## What a "Playbook" Actually Is

A playbook is not a tool. It is a written sequence of steps that turns a recurring task into a trigger-based workflow. I keep mine in a plain markdown file. Each playbook has four fields: trigger, action, output, and failure mode. That last one matters more than people admit.

Example:

- Trigger: new email arrives in a specific Gmail label
- Action: parse the subject line, extract order ID
- Output: append row to a Google Sheet
- Failure mode: if parse fails, forward original email to me with subject "PARSE FAILED"

The failure mode is the field most people skip. I skipped it for a year. Every silent failure cost me more time than the automation saved.

## The Free Stack I Actually Use

I tested paid tools. I keep returning to these because their free tiers are genuinely generous when you build with them deliberately.

**Make (formerly Integromat)** — free tier gives 1,000 operations per month. An operation is one module execution. A simple two-step automation is two operations per run. That is 500 runs per month, which is plenty for personal and small-business use. I run seven scenarios there.

**n8n self-hosted** — free and open source. I run it on a free Oracle Cloud instance. Setup took me about ninety minutes following their Docker documentation. It has no operation limits, which is why it is my heavy-lifting tool for anything that runs more than a few hundred times per month.

**Google Sheets + Apps Script** — free with any Google account. I use Sheets as a database and Apps Script as a cron engine. Time-driven triggers run every hour, every day, or on specific weekdays. I have a script that checks a folder of receipts and logs them to a sheet every morning.

**Telegram Bot API** — free. I use bots as notification sinks. Every automation that needs to alert me sends a message to a private chat. Setup is creating a bot via BotFather and grabbing the token. Total time: four minutes.

**PythonAnywhere free tier** — free. Good for small scheduled Python scripts. The free tier allows one daily scheduled task. I use it for a script that pulls RSS feeds and deduplicates them against a list.

## Playbook 1: The Inbox Triage

This is the one I recommend building first because it saves the most hours per week.

Trigger: Gmail filter labels an email "needs-action"
Action: Make scenario extracts sender, subject, and a snippet, then writes to a Notion database
Output: a Notion page with a "next action" field pre-filled to "reply"
Failure mode: if Notion API fails, the email gets a star and a Telegram ping

I process roughly 40 emails per day this way. Before: I scanned the inbox three times daily. After: I open the Notion view once. Saved time: about 35 minutes per day.

The honest limitation: Notion's API is rate-limited on the free plan at three requests per second. If I get a burst of emails, the Make scenario queues them. Occasionally a run fails and I retry manually. It is rare but it happens.

## Playbook 2: The Receipt Logger

Trigger: new file dropped into a Google Drive folder called "Receipts-Inbox"
Action: Apps Script reads the file name, parses the date and amount using a regex, writes to a Google Sheet
Output: a row in "Expenses" sheet with columns for date, vendor, amount, currency
Failure mode: if regex does not match, the file gets moved to a "Needs Review" folder

I drop phone photos of receipts into that folder throughout the week. On Sunday I review the sheet and the review folder. Total weekly time: ten minutes instead of forty-five.

The regex is the fragile part. Vendors format receipts differently. I maintain a list of about fifteen patterns and add new ones when a parse fails. That maintenance is the trade-off: the automation is never fully finished. It needs tending.

## Playbook 3: The Content Digest

Trigger: daily at 7 AM via PythonAnywhere cron
Action: Python script fetches five RSS feeds, deduplicates against a stored list of URLs, and sends me a Telegram message with the new titles and links
Output: one Telegram message per day with new items only
Failure mode: if a feed is down, log to a file and skip; do not crash the whole run

This one took me about two hours to build. It saves me roughly twenty minutes of manual feed-checking per day and, more importantly, removes the temptation to browse. The script is about sixty lines of Python using feedparser and requests.

## Build Order I Recommend

1. Start with Playbook 1. Email is the highest-volume recurring task most people have.
2. Add Playbook 2 once you are comfortable with Apps Script. It teaches you file handling and regex.
3. Add Playbook 3 last. RSS and Telegram introduce you to API calls and scheduled execution.

Do not build all three in one weekend. Build one, run it for two weeks, fix its failure modes, then start the next. I built all three in a month and spent the second month fixing edge cases I had not anticipated.

## The Honest Limitation

Free tiers have ceilings. Make's 1,000 operations per month sounds large until you build a scenario with six modules that runs fifty times a day. n8n self-hosted has no ceiling but requires you to maintain the server, apply updates, and debug Docker issues at 11 PM when something breaks. PythonAnywhere's free tier sleeps after inactivity and can miss a scheduled task if the timing is off.

The real cost of zero-cost automation is not money. It is attention. Each free tool has a quirk you will learn only by running it. Budget an hour per week for maintenance across all your autom
