# Zero-cost automation

# Zero-Cost Automation: How I Replaced Paid Tools With Free Ones

I used to pay for three automation tools at once. Between them, I was spending about $120 a month to move data between apps I already used. The embarrassing part was that most of the workflows were trivial: copy a row, send an email, ping a chat channel when something changed. I finally decided to rebuild everything on free tiers and self-hosted tools. The result was a stack that cost $0 and handled 90% of what I actually needed.

Here is the exact setup, in case you want to do the same.

## The Stack I Landed On

Four tools, all free:

- **n8n (self-hosted)** for multi-step workflows and conditional logic
- **Google Apps Script** for anything that lives inside Google Workspace
- **GitHub Actions** for scheduled and event-driven jobs
- **Webhooks (free endpoints)** for connecting services that do not have native integrations

I run n8n on a free Oracle Cloud Always Free VM: 2 OCPUs, 12 GB RAM, 200 GB block storage. That machine is genuinely free, not a trial. It is slower than a paid instance and occasionally reboots without warning, but for automation that runs every few minutes it is plenty.

## The First Workflow I Rebuilt: Lead Capture to CRM

My paid tool was doing one thing: when a form submission hit my site, it created a contact in my CRM, sent a welcome email, and posted a message in Slack.

Rebuilding it took about two hours.

1. I created a webhook node in n8n as the entry point.
2. Added an HTTP node to POST the contact to my CRM's REST API, including the API key from their docs.
3. Added an email node using SMTP credentials from my mail provider's free tier.
4. Added a Slack node using a free incoming webhook URL.
5. Added an IF node so that duplicate emails get skipped instead of creating duplicate contacts.

The key detail most people miss: deduplication. My paid tool handled this silently. In n8n I had to add the IF node myself, checking whether the email already existed via a quick GET request to the CRM search endpoint. That added maybe twenty minutes of debugging, but it also meant I understood the failure mode, which the paid tool had hidden from me.

## Scheduling Without a Cron Server

For scheduled jobs I use GitHub Actions. The free tier gives 2,000 minutes per month on public repos and 500 on private ones. A typical job of mine runs in under two minutes, so I can fit roughly 1,000 runs a month on a private repo before paying anything.

A minimal workflow file looks like this:

```yaml
name: daily-sync
on:
  schedule:
    - cron: '0 6 * * *'
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: node sync.js
```

I store secrets in the repository's Actions secrets, never in code. The `sync.js` script calls whatever APIs I need. For longer jobs I split them into separate workflows so a single failure does not block the others.

## Google Apps Script for the Boring Stuff

Anything inside Google Workspace I keep inside Apps Script, because the triggers are built in and free. I have three scripts running:

- A daily export of new sheet rows to a CSV uploaded to cloud storage
- An email parser that labels and forwards specific inbound messages to a n8n webhook
- A calendar reminder that posts to a chat webhook one hour before certain events

Apps Script gives 6 minutes of execution time per run on a standard account. That sounds small, but most of my scripts finish in under ten seconds. The trick is to batch operations: fetch all rows at once with `getValues()`, process in memory, then write once with `setValues()`. Row-by-row API calls will eat your time budget instantly.

## Where Zero-Cost Actually Breaks Down

The honest trade-off: you are trading money for maintenance time. When a paid tool breaks, support exists. When my self-hosted n8n breaks at 2 AM because Oracle rebooted the VM, I am the support. I have mitigated this by writing a small health-check script that pings n8n's webhook every five minutes and emails me if it stops responding. That catches most issues within the hour.

The other limitation is integration breadth. Paid tools have hundreds of pre-built connectors. With n8n and HTTP nodes I can connect to anything with an API, but I have to read the docs, handle auth, and deal with pagination myself. For obscure services this can take an hour per integration. If your workflows involve many niche SaaS tools, the zero-cost stack will cost you time instead of money.

## My Recommendation

Start with one workflow, not a full migration. Pick the automation you pay the most for that does the simplest thing, rebuild it on n8n or Apps Script, and run both in parallel for two weeks. If the free version is reliable, cancel the paid one. Repeat for the next workflow. After three months I had cut $120 a month down to $0, and more importantly, I understood every failure point in my own pipeline, which no paid dashboard ever gave me.

If you want the n8n workflow JSON I used for the lead-capture example, I keep it in a public repo. Drop a comment and I will link it.
