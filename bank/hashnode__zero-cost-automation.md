# Zero-cost automation

# Zero-Cost Automation: The Stack I Run for $0/Month

I run about a dozen automations that would cost roughly $80/month if I paid for a no-code platform. They cost me nothing. Not because I found secret free tiers, but because I stopped reaching for SaaS tools first and started asking which part of the job actually needs money.

Here is the exact stack, the order I build in, and the one place where "free" bites back.

## The rule I use before building anything

Every automation request gets one question: *Does this need a human decision, or just a human trigger?*

If it needs a decision, I leave it manual. If it just needs a trigger (time of day, new row, new email, webhook), it is a candidate. About 70% of the "automation" work I see people do is actually decision work dressed up as triggers. Filtering those out is what keeps the stack small.

## Layer 1: Google Apps Script (the workhorse)

Cost: $0. Limits: 6 minutes execution per run, 20,000 calls/day, 50MB email per day.

This handles maybe 60% of my automations because most of my data already lives in Google Sheets and Gmail.

Concrete example: invoice follow-ups. A Sheet has columns: client, amount, due date, status. A script runs at 9am, filters rows where due date is within 3 days and status is "sent", and emails the client a reminder with the amount pulled from the cell. It also updates the status column to "reminded" and logs the send in a second tab.

The script is ~40 lines. The trigger is set inside Apps Script under Triggers → Time-driven → Day timer. No server, no cron job, no third-party service.

The 6-minute ceiling matters. If you are processing more than a few thousand rows, split the work into batches and store a cursor in PropertiesService so the next run continues where it stopped.

## Layer 2: n8n self-hosted (the flexible one)

Cost: $0 if you already have a $5 VPS or run it on a machine that is already on. I run it on a small cloud instance I already pay for for other reasons, so the marginal cost is zero.

n8n is open source and self-hostable. The reason I picked it over Zapier: a free Zapier tier gives you 100 tasks/month and single-step zaps. n8n gives you unlimited tasks and multi-branch workflows.

What I actually run in it:
- A webhook that receives a form submission, creates a row in Airtable (free tier), posts a summary to a Discord channel, and emails me only if the submission matches a keyword.
- A nightly workflow that pulls a CSV from an FTP folder, cleans columns with a Code node, and writes to a database.

The Code node is the killer feature. When a no-code tool gets stuck on an edge case, you drop into JavaScript and move on instead of waiting for a feature request.

## Layer 3: GitHub Actions (the scheduler I already had)

Cost: $0 on public repos, 2,000 minutes/month on private repos.

I use this for anything cron-like that is too awkward in Apps Script. A Python script that scrapes a public page, parses it, and commits the result to a repo. The repo then acts as a tiny database with full history.

Setup is three files: the script, a requirements.txt, and a workflow YAML with a schedule cron. Total setup time was about 20 minutes. The free minutes have never run out because each run is under two minutes.

## Layer 4: Shell scripts on a machine that is already on

Cost: $0.

The most underrated automation layer. If you have a laptop or desktop that is on during work hours, a bash script plus `cron` or Task Scheduler covers a surprising amount. I use this for local file operations: renaming downloaded files, moving screenshots into dated folders, zipping project archives at end of day.

No cloud, no account, no API key. The trade-off is obvious: if the machine is off, the job does not run.

## How I decide which layer to use

1. Is the data in Google Workspace? Apps Script.
2. Is it a webhook-driven flow with branching? n8n.
3. Is it a scheduled script that needs a runtime I do not have locally? GitHub Actions.
4. Is it local file work on a machine that is always on? Shell + cron.

I do not mix layers for one workflow. A single automation lives in one layer. Cross-layer chains (Apps Script triggering n8n via webhook) are where debugging becomes painful, so I avoid them unless there is no other way.

## The honest limitation

Free automation is cheap in money and expensive in maintenance. Free tiers change. A platform I relied on for two years quietly cut its free allowance and broke three workflows in a week. Self-hosted tools need updates, security patches, and the occasional 2am restart when a container dies.

The real cost is not the subscription. It is the attention. I budget roughly one hour per month per automation for upkeep, and that number has held steady across years. If you are not willing to spend that hour, pay for a managed tool. The managed tool is not buying features; it is buying the hour back.

## Where I would start if I were beginning again

Pick one painful, repetitive task. Time how long it takes per week. Build the automation in the layer that matches the data. Run it for a month. Only then build the second one.

The stack above looks impressive as a list. It was built one workflow at a time, each one earning its place by saving more time than it cost to maintain. That is the only metric that matters.
