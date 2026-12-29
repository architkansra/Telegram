# Zero-cost automation

# Building a Zero-Cost Automation Loop for Online Earnings

I spent six months paying for automation tools before I realized I could replace almost every paid step with free alternatives. My first online earning system relied on a chain of paid apps: a landing page builder, an email sequencer, a spreadsheet connector, and a notification service. The monthly bill was small at first, but it crept up as volume grew. I rebuilt the same pipeline using only free tiers and self-hosted open-source tools. It has run without a subscription cost since I switched.

Here is the exact stack and workflow I use.

## The zero-cost stack

I combine four layers. None of them require a credit card to start, and none of them charge per successful execution once you stay inside their free limits.

- **Trigger and scheduling:** GitHub Actions. The free tier provides enough monthly minutes to run a daily or hourly check without hitting the cap.
- **Logic and data movement:** n8n self-hosted via Docker on a free Oracle Cloud Always Free instance. This gives me a visual workflow builder without the per-operation pricing of cloud automation platforms.
- **Storage:** Google Sheets through Google Apps Script. It acts as a lightweight database for leads, payouts, and logs.
- **Delivery:** Gmail and Telegram. Gmail handles outgoing email through Apps Script, and Telegram bots send instant alerts using the free Bot API.

## The workflow: lead capture to payout tracking

I use this loop for a simple affiliate funnel: capture a lead, qualify it, log it, and get notified when a conversion happens.

**Step 1: Capture.**  
A static HTML form hosted on GitHub Pages sends submissions to a Google Apps Script web app. The script appends the row to a Google Sheet and sends a confirmation email to the lead. Cost: $0.

**Step 2: Qualify.**  
Every morning at 08:00, a GitHub Actions workflow runs a Python script that reads the sheet, flags leads with incomplete email formats, and moves qualified rows to a second tab labeled "Ready." Cost: $0.

**Step 3: Enrich and notify.**  
An n8n workflow polls the "Ready" tab every 30 minutes. For each new row, it sends a Telegram message to my private bot with the lead details and a one-click approval button. Cost: $0.

**Step 4: Conversion tracking.**  
When a sale occurs, I paste the transaction ID into the sheet. Apps Script detects the new entry, calculates the commission based on a fixed rate I hard-coded, and sends me a summary email every Friday. Cost: $0.

The entire chain runs on free infrastructure. The only manual step is pasting transaction IDs, which takes about two minutes per week.

## Honest limitation

Self-hosting n8n on a free cloud instance means I am responsible for uptime. If the instance stops or I exceed the free compute hours, the workflow pauses until I restart it. I traded convenience and guaranteed reliability for zero monthly fees. For a side project, that trade-off is acceptable; for a high-volume income stream, I would eventually budget for a paid VPS or managed automation service.

## What to avoid when starting free

Do not chain too many free-tier services together. Each hop adds a failure point, and debugging a broken link between a GitHub Action, a Docker container, and a Google Sheet takes longer than paying for a single integrated tool. Start with one automation, prove it works for thirty days, then add the next step.
