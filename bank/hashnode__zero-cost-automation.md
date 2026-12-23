# Zero-cost automation

# Zero-Cost Automation: The Stack I Actually Use to Run Repetitive Work for Free

I spend roughly two hours a month maintaining automations that remove about forty hours of manual work. The entire stack costs zero dollars. That number is not a marketing claim; it is the reason I stopped paying for a $29/month automation subscription and rebuilt the same flows with free tools. The trade-off is real, and I will get to it at the end.

## What "Zero-Cost" Actually Means

Zero-cost does not mean zero effort. It means the bill is zero while the labor moves from clicking buttons to writing logic once. Every tool below has a free tier, a self-hosted option, or a free program I have personally used for more than a year.

The four building blocks:

1. **Triggers and webhooks** — something happens (form submit, email, schedule).
2. **Logic** — filter, transform, branch.
3. **Actions** — write to a sheet, send a message, create a task.
4. **Observability** — logs and failure alerts so a broken flow does not silently rot.

## The Tool Map I Use

**Google Apps Script** — best for Google Workspace glue. Free quotas I actually hit: 90 minutes of script runtime per day, 20,000 URL fetch calls per day, and 100 MB of email sent per day. I use it to parse Gmail labels, append rows to Sheets, and send templated emails. Triggers run every 5 minutes, hourly, or daily.

**Make (formerly Integromat)** — free tier gives 1,000 operations per month and 2 active scenarios. An "operation" is one module execution, so a 5-step scenario running 200 times uses 1,000 operations. I reserve Make for multi-step flows that need visual branching and native app integrations.

**Zapier** — free tier is 100 tasks per month across 5 single-step Zaps. I use it only for the simplest bridges: "new Typeform response → Slack message." Anything with a filter or formatter eats the task budget fast.

**n8n (self-hosted)** — unlimited executions, unlimited workflows. I run it on an Oracle Cloud Always Free VM (2 OCPU, 12 GB RAM, ARM). Setup is one `docker compose up`. The catch: you own uptime, backups, and upgrades.

**GitHub Actions** — 2,000 minutes per month on private repos, unlimited on public repos. I use scheduled workflows (`cron: '0 9 * * 1-5'`) for data pulls, report generation, and scraping tasks that need a clean Python environment. Artifacts and logs are free and searchable.

**Cron + Python on the same VM** — for jobs that do not need a UI: nightly CSV cleanup, log rotation, database backups to object storage.

## A Concrete Flow: Lead Capture to CRM and Email

Here is a real flow I run for a small service business. It replaces a Zapier Pro subscription.

**Trigger:** A Tally form posts a webhook.

**Step 1 — n8n receives the webhook.** A single workflow node. No polling, no delay.

**Step 2 — Normalize.** A Code node maps fields to a canonical shape:

```js
return [{
  json: {
    name: $json["Full name"].trim(),
    email: $json["Email"].toLowerCase().trim(),
    source: "tally-contact",
    received_at: new Date().toISOString()
  }
}];
```

**Step 3 — Dedupe.** An HTTP node queries a Google Sheet via the Sheets API using `email` as the key. If a row exists, the flow stops. This single check prevented 31 duplicate entries in one month.

**Step 4 — Write.** Append a row to the Sheet with status `new`.

**Step 5 — Notify.** Post a Slack message with the lead summary.

**Step 6 — Auto-reply.** Send a templated email via Gmail OAuth with a 2-hour response-time promise. I rate-limit this to 50 sends per day to stay inside Gmail sending limits.

**Failure path:** If any node errors, an Error Trigger node sends me a
