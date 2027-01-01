# Automation side hustles

# How I Run Automation Side Hustles Without Quitting My Day Job

I charge between $150 and $400 per automation build. Most take under ten hours. My first client paid me $200 to copy Google Form responses into a spreadsheet and send a confirmation email. I built it with Google Apps Script in an afternoon. Three years later I still have two clients on monthly maintenance plans, and I do this work entirely on weekends and evenings.

Here is how the side hustle actually works, what I charge, and where it breaks down.

## What I build

I do not build AI agents or complex machine learning pipelines. I build boring, repeatable movers of data. The jobs that pay are usually one of these:

- New website form submissions added to a CRM and Slack channel
- Shopify orders synced to Airtable with a shipping label generated
- Invoices created from a spreadsheet and emailed as PDFs
- Leads scraped from a directory and cleaned into a Google Sheet
- Calendar bookings added to a project board with a welcome sequence

The common thread is that a human is currently copying and pasting between two tools, and they are tired of it.

## My stack

I keep the toolbox small so I do not spend weekends learning new software.

- **Make** (formerly Integromat) for visual workflows. It handles triggers, filters, and error routes better than Zapier for multi-step logic.
- **Airtable** as a lightweight database when the client does not have one.
- **Google Apps Script** for anything inside Google Workspace. It is free and runs on Google's servers.
- **Python with Playwright** for sites that have no API and require clicking through pages.
- **Stripe** for collecting build fees and maintenance payments.
- **Loom** for recording walkthroughs so clients can see how the automation works without a live call.

I avoid custom servers unless the client specifically asks for them. Serverless functions cost money to monitor, and I do not want to wake up to a crashed Node.js process at 11 p.m.

## Finding work

My first three clients came from Upwork. After that, referrals did the heavy lifting. I also post in niche business forums where owners complain about manual data entry. A landscaping company found me because I answered a thread about automatically turning Typeform entries into job sheets. I charged $350 for that build and $75 per month to keep it running.

Direct outreach works best when I show a Loom video of a similar automation I already built. I do not cold email with a generic pitch. I say, "I noticed you manually enter event registrations into your mailing list. I built a version of that for a client last month. Here is a two-minute video of it running."

## Pricing and numbers

I price by the project, not by the hour, because clients hate watching the clock while I debug an API connection.

- **Simple build:** $250 to $500. One app to one app, under five steps.
- **Medium build:** $600 to $1,200. Multiple conditions, error handling, or a spreadsheet/database in the middle.
- **Maintenance:** $50 to $150 per month per client. Covers API changes, broken connections, and minor tweaks.

My effective hourly rate lands around $60 to $100 once I include client communication and revisions. I require 50 percent upfront for builds over $300. The rest is due before I hand over access or documentation.

## A typical project walkthrough

A client sells digital templates through Shopify. They want every new order added to Airtable, tagged by product type, and notified in a Slack channel. They also want a PDF receipt emailed
