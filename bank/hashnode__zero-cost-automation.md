# Zero-cost automation

# Zero-Cost Automation: How I Replaced 6 Hours of Repetitive Work With Free Tools

I used to spend roughly six hours every week on tasks that followed the exact same pattern: copy data from one place, paste it somewhere else, send a notification, update a tracker. The work wasn't hard. It was just relentless, and it never got more interesting no matter how many times I did it.

So I automated it. Not with a paid SaaS subscription or a consultant — with tools that cost nothing and a weekend of setup time. This is what that stack looks like, where it breaks, and what I'd do differently.

## What "Zero-Cost" Actually Means

Zero-cost automation isn't magic. It usually means one of three things:

1. **Free tiers** of paid products, with hard monthly limits.
2. **Open-source tools** you self-host on hardware you already own.
3. **Built-in automation features** inside tools you already pay for (email rules, spreadsheet macros, CI runners).

The skill is chaining these together so the limits never bind. My rule of thumb: never depend on a single free tier's generosity for a critical path. Always have a fallback or a buffer.

## The Stack I Actually Use

### 1. Trigger layer — Google Apps Script

Every automation needs a "when." For me, that's usually a form submission, a new row in a spreadsheet, or a scheduled time. Google Apps Script is free, runs on Google's infrastructure, and can be triggered by Sheets, Forms, Gmail, or a clock.

A minimal scheduled trigger looks like this:

```javascript
function runDailySync() {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Leads');
  const rows = sheet.getDataRange().getValues();
  // process rows, call webhooks, etc.
}
```

You set the trigger via `Triggers → Add Trigger → Time-driven`. No server, no cron daemon, no cost.

**Honest caveat:** Apps Script has a 6-minute execution limit per run and daily quotas (URL fetches, email sends). If your job grows, you'll hit them. Plan for that on day one.

### 2. Orchestration layer — n8n (self-hosted)

For anything with more than two steps, I use n8n running on an old laptop I already owned. Self-hosted n8n is free and unlimited — no per-execution pricing, no task caps.

My instance runs a workflow that:

- Polls a Google Sheet for new rows every 5 minutes.
- Enriches each row via a free API (Hunter.io's free tier gives 25 searches/month; enough for low volume).
- Posts a formatted message to a Slack channel.
- Logs the result back to the sheet.

The visual builder makes debugging painless. When a node fails, you see exactly which one and why, with the input data attached.

### 3. Scheduling fallback — GitHub Actions

When I need something to run on a cron schedule and don't trust my laptop to stay awake, I use GitHub Actions' free tier (2,000 minutes/month on private repos, unlimited on public). A workflow file like this runs a Python script on a schedule:

```yaml
name: daily-report
on:
  schedule:
    - cron: '0 9 * * *'
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt
      - run: python report.py
```

2,000 minutes is roughly 33 hours of compute per month. For lightweight scripts, that's effectively infinite.

### 4. Glue — webhooks and free email

Most tools talk to each other over HTTP. When they don't, I use a free email inbox as a message bus: one system emails a structured subject line, a script parses it. Ugly, but it works when APIs don't exist. I've used this to bridge a legacy tool that only exports via email to a modern pipeline. It's not elegant, but it's free and reliable.

## A Concrete Example: Lead Intake Pipeline

Here's the actual pipeline I built, with the cost next to each step:

| Step | Tool | Monthly cost |
|------|------|-------------|
| Form submission | Google Forms | $0 |
| Trigger + data capture | Google Apps Script | $0 |
| Enrichment (25 lookups) | Hunter.io free tier | $0 |
| Orchestration + routing | n8n (self-hosted) | $0 |
| Notification | Slack free tier | $0 |
| Logging + reporting | Google Sheets | $0 |

Total: $0. Setup time: one weekend. Maintenance: about 30 minutes per month checking logs and rotating API keys.

Before: ~6 hours/week of manual copy-paste. After: ~30 minutes/week of oversight. That's roughly 23 hours/month reclaimed, and the pipeline has run without a paid dependency for over two years of continuous use in my setup.

## The Honest Limitation

Free automation is **fragile in ways that paid automation isn't.** Three specific pain points I've hit:

1. **Free tiers change.** A provider can cut limits or kill a feature with 30 days' notice. I've had a free API I depended on reduce its allowance overnight. Mitigation: keep a list of which automations depend on which free tier, and have a manual fallback documented for each.

2. **Self-hosted means you're on-call.** When n8n goes down at 2 AM because my laptop updated, nobody pages me except my own broken workflow. There's no SLA. If uptime matters for a given process, free self-hosting
