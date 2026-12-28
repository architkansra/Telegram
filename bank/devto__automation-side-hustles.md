# Automation side hustles

# How I Turned Spare-Time Automation Scripts Into a Steady Side Hustle

I did not plan to sell automation. I started because a friend asked me to stop manually copying invoice rows from email into a spreadsheet. I wrote a small script, charged $150, and realized the same bottleneck existed in dozens of small businesses.

The work is not glamorous. Most clients do not want "AI strategy." They want fewer manual steps between two tools they already use. That gap is where the money is.

## What I Actually Sell

I sell three things, in this order of frequency:

1. **Data movement** — moving records from form submissions, inboxes, or CSV exports into a CRM, accounting tool, or spreadsheet.
2. **Alerts and routing** — sending a message to the right person when a condition is met, such as a high-value lead or a failed payment.
3. **Scheduled cleanup** — nightly or weekly jobs that reconcile duplicates, archive old rows, or refresh dashboards.

Notice that none of these require a custom app. They require connecting systems that already exist and making the handoff reliable.

## My Default Stack

I keep the stack boring on purpose. Boring stacks are debuggable at 11 p.m.

- **Make (formerly Integromat)** for visual workflows. I reach for this first because the error handling panel shows exactly which module failed and what payload it received.
- **n8n** when a client wants to self-host or when data cannot leave their server. I run it on a small VPS with Docker.
- **Python + cron** for anything Make struggles with: large CSVs, fuzzy matching, or custom API pagination.
- **Google Apps Script** for clients whose entire business lives in Sheets and Gmail. It is free, and non-technical clients can read it.

A typical project uses two of these together. Example: Make catches a webhook from a form, calls my Python endpoint for deduplication, then writes to Google Sheets.

## Finding Clients Without a Portfolio

I did not build a portfolio site first. I used three channels:

- **Existing network.** I asked ten former coworkers what task they hated most. Three gave me real work.
- **Local service businesses.** Dentists, contractors, and agencies have high lead volume and low tolerance for manual data entry. I offered a free audit of their lead intake process.
- **Freelance platforms.** I searched for "Zapier" and "Make" gigs, then pitched a fixed-scope build instead of hourly work. Fixed scope closes faster because the buyer knows the total cost.

The audit is the real sales tool. I spend 30 minutes screen-sharing, count their manual steps, and estimate hours saved per week. If I can show 10 hours saved weekly, a $1,200 build pays for itself in about a month of labor.

## Pricing That Survives

I learned
