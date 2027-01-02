# Zero-cost automation

# Zero-Cost Automation: The Stack I Use to Run Five Workflows for $0

I run five automations that save me roughly six hours a week, and my monthly bill for all of them is zero. That is not a trick or a coupon code. It is a set of free tiers, open-source tools, and one self-hosted app stitched together with a rule: automate the repeats, keep the humans for decisions.

This is the exact stack, the five workflows, and the one trade-off that makes "free" less free than it sounds.

## The Principle I Build Around

Automation fails when it tries to replace judgment. So I only automate steps that are identical every time: moving data between tools, sending a templated message, checking a condition, copying a file. If a step requires taste, context, or a decision that could change the outcome, it stays manual. That single rule keeps my automations boring, reliable, and cheap.

## The Stack (and What Each Piece Actually Does)

- **Google Apps Script** — free, runs inside Google Sheets/Docs/Gmail. I use it for anything involving Google data. Limits: 6 minutes per execution, 90 minutes per day total. Enough for my use.
- **Make (free tier)** — 1,000 operations per month. I use it as the glue between non-Google apps (Airtable, Stripe, Mailchimp). One "operation" = one module run, so a 4-step scenario costs 4 operations per trigger.
- **GitHub Actions (free tier)** — 2,000 minutes per month. I use it for scheduled jobs and small scripts in Python or Node.
- **n8n self-hosted** — open source. I run it on a free Oracle Cloud Always Free ARM instance. No operation limits, but I own the uptime.
- **cron-job.org** — free cron triggers for public URLs. Used to wake up endpoints or fire lightweight webhooks.

## Workflow 1: Lead Capture to Sheet + Welcome Email

Trigger: a form submission on my site (Tally, free tier).
1. Tally webhook fires to a Make scenario.
2. Make adds a row to Google Sheets with timestamp, name, email, source.
3. Make checks the source field; if "newsletter", it adds the contact to my Mailchimp audience.
4. Make sends a templated welcome email via Gmail.

Cost: ~4 operations per lead. At 1,000 free operations, that's ~250 leads a month before I touch a paid plan.

## Workflow 2: Scheduled Content Checks

Trigger: GitHub Actions cron, every morning at 06:00 UTC.
1. A Python script pulls my published article URLs from a CSV.
2. It checks HTTP status and flags anything returning non-200.
3. Results push to a Slack webhook (free Slack workspace).
4. If any URL is dead, the script opens a GitHub issue with the list.

Cost: ~2 minutes of Actions time per run. Negligible against 2,000 free minutes.

## Workflow 3: Invoice Reminder Sequence

Trigger: Google Apps Script, time-driven, daily at 09:00.
1. Script reads a "Invoices" sheet with columns: client, amount, due date, status.
2. For rows where due date is 3 days away and status is "sent", it emails the client a reminder.
3. For rows 7 days overdue, it emails me a escalation note.
4. It updates the status column to "reminded" to prevent duplicate sends.

This one paid for itself in recovered invoices within the first month. The script is 40 lines of JavaScript.

## Workflow 4: Social Cross-Post with Manual Approval

Trigger: new row in an Airtable "Publish queue" table.
1. Make detects the new row.
2. Make formats the post for X and LinkedIn and posts to a private Slack channel as a draft with buttons.
3. I click "Approve" or "Edit" in Slack.
4. On approve, Make publishes to both platforms.

The approval step is the human checkpoint. I tried full auto-posting once and published a typo to 2,000 followers. Never again.

## Workflow 5: Weekly Backup and Export

Trigger: GitHub Actions, Sunday 02:00 UTC.
1. Script exports my Airtable base to JSON via the Airtable API.
2. Script exports my Google Sheet (invoices, leads) to CSV.
3. Both are committed to a private GitHub repo with a dated commit message.
4. A final step pings me on Slack: "Backup done, N files."

Total: one commit per week, ~3 minutes of Actions time.

## The Honest Trade-Off:
