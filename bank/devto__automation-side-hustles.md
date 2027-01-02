# Automation side hustles

# How I Built a $2,400/Month Automation Side Hustle (And the One Task I Still Do By Hand)

I'm a backend developer with a full-time job, and for the last couple of years I've run a small automation practice on the side. Not an agency. Just me, a VPS, and a handful of repeat clients. The work is simple to describe: a business has a process that a human does by hand every week, I replace the human with a workflow, I charge for the build, and I optionally charge a small monthly fee to keep it running.

This post is the honest version — the pricing, the stack, the delivery process, and the one part of the job I refuse to automate.

## What I Actually Sell

I don't sell "automation" as a buzzword. I sell a specific outcome with a fixed price:

- **Lead intake → CRM → Slack notification → email reply** — $450
- **Invoice reconciliation (bank CSV vs. accounting tool)** — $600
- **Daily report pulling from 3 APIs into a Google Sheet** — $350
- **Form submission → PDF generation → Drive upload → email** — $500

Each of these is scoped to a single workflow with a single trigger and a single happy path. If a client wants branching logic, error handling, or retries, that's a second workflow with its own price. Scoping this way is what keeps projects from ballooning into 40-hour nightmares.

Average invoice: **$620**. Average build time: **6 hours**. That's roughly $100/hour effective, which is far better than my day job rate.

## The Stack

I keep it boring on purpose.

- **n8n** (self-hosted on a $6/month VPS) for anything with heavy logic, loops, or custom code. I write JavaScript in Code nodes when the visual editor gets awkward.
- **Make** for clients who want to own and edit the workflow themselves. The UI is friendlier, and handoff is cleaner.
- **Zapier** only when a client already pays for it and refuses to migrate.
- **Postgres** on the same VPS for logging every execution — timestamp, input hash, output, error. This single table has saved me more debugging hours than any other tool.
- **Uptime Kuma** to ping each webhook URL every 5 minutes and alert me on Telegram when something dies.

I do not use Airtable as a database. I do not use Notion as a backend. Every time I've tried, I've regretted it within a month.

## How I Find Clients

Three channels, in order of what actually works:

1. **Cold outreach on LinkedIn.** I search for titles like "Operations Manager" or "Head of RevOps" at companies between 10 and 200 employees. I send a short message: "I noticed your team probably does X by hand. I build automations for exactly that. Want a 15-minute audit, no cost?" Reply rate is low — around 8% — but the ones who reply have a real problem and a budget.
2. **Upwork.** I filter for "automation" jobs posted in the last 24 hours and bid within the first hour. I keep a template that references the client's exact tool stack. Win rate: about 1 in 6 bids.
3. **Referrals.** Once a client sees a workflow run reliably for 30 days, they mention it to someone. This is the only channel that scales without extra effort.

I also offer a **$150 paid audit** — a 45-minute call plus a written one-pager listing the top 3 automations worth building, with rough prices. About 40% of audit clients convert to a build within two weeks. The audits that don't convert still paid for my time.

## The Delivery Process (5 Steps)

1. **Scope call (30 min).** I ask the client to walk me through the manual process while screen-sharing. I record it. I do not trust written SOPs — they're always out of date.
2. **Build in staging.** I build the workflow in a dev environment with fake data. I add idempotency keys so a webhook firing twice doesn't create duplicate records.
3. **UAT with real data.** The client runs 10 real cases. I sit on the call and watch. Every edge case they hit becomes a node in the flow.
4. **Deploy + monitoring.** I move it to production, set up logging, and configure alerts. I also write a one-page "what to do when it breaks" doc.
5. **Handoff or retainer.** Either I hand over credentials and they own it, or they pay $60/month for me to monitor and patch.
