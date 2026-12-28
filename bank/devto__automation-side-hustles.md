# Automation side hustles

# How I Turned Boring Admin Work Into a $1,200/Month Automation Side Hustle

I charge small businesses to make their repetitive tasks disappear. Not AI chatbots, not fancy machine learning—just glue between the apps they already use. The pitch is simple: "You're copying data from email to spreadsheet to CRM by hand. I'll make that happen automatically, and you'll pay me once for the build and a small fee to keep it running."

This post is the playbook I wish I had when I started: what I actually build, what I charge, the tools I use, and the one trade-off that almost made me quit.

## The Three Workflows That Pay the Bills

I don't take every automation request. I stick to three templates that I can build fast and support easily.

**1. Lead capture → CRM → follow-up email.** A form submission (Typeform or a plain Google Form) triggers a Make scenario that creates a contact in HubSpot (or Notion, for smaller clients), tags it by source, and sends a templated welcome email via Gmail. Build time: about 90 minutes. I charge $600.

**2. Invoice + payment reminder loop.** When a Stripe payment succeeds, a webhook fires n8n, which generates a PDF invoice from a template, uploads it to Google Drive, logs the row in Airtable, and schedules a follow-up email 14 days later if a second payment is due. Build time: 2-3 hours. I charge $900.

**3. Weekly reporting digest.** Every Monday at 7 AM, a scheduled n8n workflow pulls metrics from Google Analytics, Stripe, and a support inbox, formats them into a Markdown summary, and emails it to the owner. Build time: 3 hours. I charge $750 plus $50/month to maintain.

That $50/month retainer is the real income. Ten clients on retainers is $500 recurring with almost no work beyond occasionally fixing a broken API token.

## My Tool Stack (and Why I Stopped Using Zapier)

- **n8n (self-hosted on a $6/month VPS):** My default for anything with sensitive data or more than 5 steps. No per-task pricing, so a client workflow that runs 10,000 times a month costs me nothing extra.
- **Make:** I use this when a client wants to own the scenario themselves. The visual builder is friendly enough that a non-technical owner can poke at it without breaking things.
- **Zapier:** I stopped using it for new builds. Task-based pricing made my margins unpredictable, and a single client's busy month could eat my profit.
- **Google Sheets + Apps Script:** Still the fastest way to prototype. Half my clients never graduate past a Sheet with a script attached, and that's fine.
- **Playwright (Python):** For the ugly jobs where there's no API—scraping a vendor portal, downloading a report that only exists behind a login. I charge a premium ($1,200+) for these because they break more often.

## How I Find Clients (Without Cold Email)

I don't do cold outreach. Every client comes from one of two places.

**Local service businesses with obvious manual processes.** Dentists, landscapers, bookkeepers, real estate agents. I sit in their office for 20 minutes, watch them work, and say "I can remove that step." One landscaper was re-typing job notes from a paper notebook into QuickBooks every Friday. I built the form-to-QuickBooks flow in an afternoon and charged $500.

**Upwork, filtered ruthlessly.** I only respond to posts that mention a specific tool ("Zapier", "Make", "Google Sheets automation") and a specific pain point. Generic "I need an automation expert" posts waste hours. I also ignore anything under $300—those clients become support nightmares.

## Pricing Rules I Live By

- **Never hourly.** Clients anchor on hours and haggle. I quote fixed prices per workflow and add 20% buffer for the inevitable "can you also..." requests.
- **Charge for the build, then charge to keep it alive.** $50-$150/month retainer covers monitoring, token refreshes, and minor tweaks. Clients who won't pay a retainer get a documented handoff and no support.
- **Scope creep gets a new quote.** The moment a request adds a new integration or a new trigger, I send a one-line email: "That's a new workflow—$400, or we can bundle it into your retainer upgrade."

## The Honest Trade-Off

Here's the part nobody mentions: **you are now on call for other people's broken processes.** An API changes, a client renames a Google Sheet column, a webhook silently fails on a Saturday night, and you get the angry email Monday morning. Retainers help, but they don't eliminate the cognitive load of owning 15 fragile glue-code pipelines across 15 different businesses.

I capped myself at 12 active clients because past that number, support ate my weekends. If you want truly passive income, this isn't it. It's leveraged, well-paid, semi-passive work—and for me, that's been worth it.
