# Zero-cost automation

# Zero-Cost Automation: Building a Full Workflow Pipeline for $0 per Month

I spent three weekends wiring together free tools and ended up with an automation pipeline that saves roughly six hours a week. The monthly bill is $0. The catch is that the savings came from my own time, not a credit card.

This article breaks down the exact stack, the limits I hit, and the one trade-off that almost made me pay.

## The Stack and Its Real Limits

Every tool below has a free tier I actually use. Numbers matter, so here they are.

- **Google Forms + Google Sheets** — unlimited responses and rows. The trigger and the database.
- **Make (formerly Integromat)** — 1,000 operations per month on the free plan. One "operation" is one module execution, so a 5-step scenario consumes 5 operations per run.
- **n8n (self-hosted)** — unlimited executions. I run it on the Oracle Cloud Always Free tier: 2 AMD-based VMs with 1/8 OCPU and 1 GB RAM each. That is enough for light to medium workloads.
- **Notion API** — free workspace, 3 requests per second per integration. Fine for task creation.
- **Gmail** — sending through the Gmail API counts against my daily sending quota (500 emails per day for personal accounts).
- **Discord webhooks** — no limit worth caring about for small teams.
- **UptimeRobot** — 50 monitors on the free plan, checking every 5 minutes. I use one monitor to ping the n8n health endpoint.

## The Pipeline I Actually Run

The scenario: a new form submission becomes a tracked task and a notification, with zero manual copying.

1. **Trigger** — A Google Form submission lands in a linked Sheet.
2. **Parse** — n8n reads the new row via the Google Sheets trigger (polling every minute on the free tier of the Sheets API).
3. **Branch** — An IF node checks whether the "priority" field equals "high". High priority goes to Discord; normal priority goes to a daily digest email.
4. **Create task** — n8n calls the Notion API to create a page in a database with properties: Title, Source, Priority, Date received.
5. **Notify** — Either a Discord webhook message or an appended line to a Gmail draft digest.
6. **Log** — A final node writes a timestamp and status back to a second Sheet tab for audit.

A typical run is 6 to 7 node executions. At 50 submissions a month, that is 300 to 350 executions — well inside Make's free 1,000 if I used Make, and irrelevant for self-hosted n8n.

## Step-by-Step Build

**1. Start with the data shape, not the tool.** I sketched the columns first: Name, Email, Request type, Priority, Timestamp. Then I built the Form to match. Changing the schema after automations exist is painful.

**2. Lock down credentials.** n8n stores credentials encrypted. I created one Google service account with Sheets and Drive read access, one Notion integration token scoped to a single database, and one Discord webhook. No personal passwords live in the workflow.

**3. Build one happy path.** I made the scenario work for a single normal-priority submission before adding branches. The IF node for priority came second.

**4. Add the failure path.** I added an Error Trigger node that sends me a Discord message if any node fails, including the execution ID. Without this, silent failures cost hours of debugging.

**5. Add monitoring.** UptimeRobot pings `https://my-n8n-instance/healthz` every 5 minutes. If n8n is down, I get an email. The Oracle VM occasionally reboots
