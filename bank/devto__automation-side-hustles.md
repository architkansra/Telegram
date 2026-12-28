# Automation side hustles

# How I Earn From Automating Boring Tasks for Small Businesses

I am a developer by day, and for a long time my side income came from the usual places: freelance React work, a WordPress site here and there, the occasional bug-fix gig. The work paid fine, but it was all billed by the hour, and every project started from zero.

The shift happened when a friend who runs a small plumbing company complained that he was spending two hours every morning copying new leads from his website form into a spreadsheet, then into his CRM, then into a Google Calendar block. I offered to wire it together for $300. It took me an hour and forty minutes. He has been paying me $75 a month to keep it running ever since, and he refers me to other tradespeople constantly.

That is the shape of the automation side hustle: you are not writing software from scratch, you are removing manual steps that a business owner already hates. Here is how I run it.

## What Counts as an Automation Gig

The work splits into three buckets, and each has a different price ceiling.

**Workflow glue (Zapier, Make, n8n).** Connect two SaaS tools that do not talk to each other. Example: new Typeform submission creates a HubSpot contact, sends a Slack message to the sales channel, and adds a row to a Google Sheet. Build time: 30 minutes to 2 hours. Price range: $150 to $400.

**Browser automation (Playwright or Selenium).** When a tool has no API, you script the UI. I have built flows that log into a supplier portal every morning, download a CSV of inventory, and email it to the buyer. Build time: 3 to 6 hours. Price range: $400 to $900. These break more often, so I only quote them when the client confirms the supplier changes the UI rarely.

**Data cleanup and reporting (Python + pandas).** A bookkeeper sends me a folder of messy CSV exports from three different POS systems. I write a script that normalizes columns, deduplicates, and outputs one clean Excel file with a summary tab. Build time: 2 to 4 hours. Price range: $250 to $600, and clients usually want it scheduled weekly.

The common thread is that none of this requires a custom app. The client keeps using the tools they already pay for. You are just the person who makes them stop doing copy-paste work.

## The Stack I Actually Use

I keep the tool count small so I can debug fast at 10 p.m.

- **Make (formerly Integromat)** for most SaaS glue. The visual canvas makes it easy to show a client what the flow does, and the error handling is better than Zapier for my taste.
- **n8n** when a client wants the workflow self-hosted for data-privacy reasons, or when the task count on Make would get expensive. I run it on a $6 VPS.
- **Playwright** for browser automation. It is faster and more stable than Selenium for the sites I hit, and the trace viewer saves me hours when a selector breaks.
- **Python with pandas and openpyxl** for the cleanup jobs. I wrap each script in a small CLI with argparse so the client (or their VA) can rerun it without me.
- **Uptime Kuma** on the same VPS to ping my critical workflows. If a daily run fails, I get a push notification before the client notices.

I deliberately avoid building custom UIs. The moment you ship a dashboard, you have signed up for frontend maintenance forever. Keep the deliverable to a working flow plus a one-page doc.

## How I Price and How I Land Clients

I stopped quoting hourly after the first three jobs. Hourly punishes me for being fast, and clients anchor on the number instead of the outcome. Now I quote flat: a workflow is $300, a browser bot is $600, a reporting script is $400. If it takes me 90 minutes, great. If it takes five hours because their API docs are wrong, that is on me, but it also means the next similar job is faster.

For finding work, I do two things.
