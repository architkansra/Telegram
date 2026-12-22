# Zero-cost automation

# Zero-Cost Automation: How I Run Workflows Without Paying for Software

I built my first zero-cost automation because I was tired of copying form entries into a spreadsheet by hand. Every week I would open the form responses, highlight new rows, and paste them into a tracking sheet. It took twenty minutes. I wrote a script that does it in thirty seconds, and it has not cost me a cent since.

The core rule is simple: only use tools with a permanent free tier, or self-hostable open-source software that runs on hardware I already own. I do not use trial accounts that expire, and I do not enter credit card numbers "just to get started."

## The stack I actually use

I keep the stack small. More tools means more breakage, and breakage costs time, which is not zero-cost.

**GitHub Actions**
I use GitHub Actions for anything that needs to run on a schedule. A repository with a `.github/workflows` folder can run a script daily, hourly, or on a cron pattern. The free tier covers personal usage, and I keep the workflows under a few minutes each so they never bump into limits. I use it to check for price changes on vendor pages, to archive old logs, and to send myself a summary message every morning.

**Google Apps Script**
For anything inside Google Workspace—Sheets, Gmail, Drive—Apps Script is built in and free. I wrote a function that watches a specific folder, moves new PDFs into a dated subfolder, and sends a Slack-style notification to a webhook. It runs on Google's servers, so there is nothing to install and no uptime to monitor.

**n8n**
When I need visual logic—if this, then that, but only if the value is over 100—I use n8n. It is fair-code and self-hostable. I run it in a Docker container on a Raspberry Pi that is already on my network for other things. The interface lets me connect HTTP requests, SQL, and email nodes without writing glue code for every step. The only cost is the electricity the Pi was already using.

**Telegram Bot API**
For alerts, I use a Telegram bot. It is free to create a bot, and the API has no subscription. My automations send messages to a private channel when a job finishes or when an error occurs. It replaces paid monitoring dashboards.

**Cloudflare Workers**
For lightweight HTTP endpoints that receive webhooks, I use Cloudflare Workers. The free tier handles far more requests than my personal automations generate. I use it to turn a form submission into a trigger that starts a GitHub Actions workflow.

## A concrete workflow: form to sheet to alert

Here is one automation I run end to end for zero dollars.

1. A visitor fills out a form hosted on a static site.
2. The form sends a POST request to a Cloudflare Worker.
3. The Worker forwards the payload to a GitHub repository dispatch event.
4. GitHub Actions receives the event, runs a Python script, and appends the data to a Google Sheet via the Sheets API.
5. The same Actions job sends a Telegram message to my phone: "New lead: [name], [email]."

Total steps: five. Total cost: zero. Time from submission to my phone: under ten seconds. Time I used to spend manually entering the same data: about fifteen minutes per submission.

## Numbers I track

I measure automation by two numbers: minutes saved per week, and failures per month.

- Minutes saved: roughly ninety minutes per week across my active workflows.
- Failures: one to two per month, usually because an external API changed a field name or a website updated its HTML structure.

I keep a plain text file in the repository that logs each run. If a workflow breaks, I check the log, see which
