# Automation side hustles

# I Run Three Automation Side Hustles That Net Roughly $1,200 a Month. Here's the Exact Playbook.

Most "side hustle" content tells you to start a YouTube channel or flip sneakers. I'd rather build a Zap.

I'm a developer by day. Nights and weekends, I sell automation. Not courses about automation. Actual working systems for people who would rather pay than learn Zapier. Over the past year and a half, three of these turned into reliable monthly income. None required a big audience, a personal brand, or venture capital. They required me to be good at boring things: webhooks, cron jobs, retry logic, and explaining to a plumber why his lead form wasn't reaching his inbox.

Here's exactly what I sell, what I charge, and where the money actually leaks out.

## Hustle 1: Workflow wiring for local service businesses ($400-$900 per build)

A roofer gets a lead through a Facebook form. Someone has to text the homeowner, create a job in the CRM, and notify the office. Usually that someone is the roofer, at 10 PM, from his truck.

I build the wire between those tools. A typical build: Facebook Lead Ads → Airtable (or their existing CRM) → automated SMS via Twilio → a Slack ping to the office with the lead's name, zip code, and a "call within 5 minutes" reminder. I charge $400 for a simple three-step flow and $900 when it includes conditional logic (e.g., route commercial leads to a different rep, or send a different SMS if the lead came from a specific campaign).

Tools: Make (formerly Integromat) for most clients because the visual editor makes handoff easy. n8n self-hosted on a $5 VPS when the client needs data to stay on their own infrastructure. Zapier only when the client already pays for it and refuses to switch.

Time per build: 3 to 6 hours, including one revision round.

The trick is the discovery call. I never quote from a form. I ask them to screen-share their current process and watch them do it manually once. Half the time they're doing something absurd like copy-pasting from an email into a spreadsheet. That's where the real pain lives, and it's the thing they'll pay to kill.

## Hustle 2: Scraping and cleaning data ($200-$600 per job)

Real estate investors want lists of properties with out-of-state owners. Recruiters want lists of companies hiring for specific roles. Agencies want competitor pricing. All of these start as "someone please go collect this."

I write Playwright scripts (Python or Node, doesn't matter much) that hit public pages, extract structured data, and dump it into a clean CSV or Google Sheet with deduplication and basic validation. A typical job: pull 2,000-5,000 rows, dedupe on a composite key, normalize phone numbers, flag rows missing email. $200 for a simple one-page scrape, $600 when it needs pagination, anti-bot handling, or proxy rotation.

I charge per deliverable, not per hour. Hourly billing punishes me for being fast, and these jobs are mostly waiting on page loads anyway.

Honest warning: this is the hustle most likely to break. Sites change layouts. Cloudflare tightens. A script I wrote in November needed three rewrites by February because the target site added a JS challenge. I now include 30 days of free fixes in the price and charge $50 per fix after that. That single change stopped me from working for free.

## Hustle 3: Automated reporting dashboards ($150/month recurring)

This is the only one that pays me while I sleep, and it's the smallest earner.

I connect a client's ad accounts, CRM, and Stripe into a single Looker Studio (or Metabase) dashboard that updates daily. The deliverable isn't the dashboard. It's the morning email that lands in their inbox at 7 AM with three numbers: leads, cost per lead, and revenue. That's it. Three numbers. They don't look at the dashboard 90% of the time.

I charge $150/month. It costs me about $8/month in tooling (n8n on the same VPS, plus a cheap proxy for one API that needs it). Maintenance is roughly 2 hours a month per client across six clients, mostly fixing broken API tokens.

I currently have six clients on this. It's the income I'd fight hardest to keep because it's the only piece that doesn't require me to be on a call.

## The actual monthly numbers

- Workflow builds: 2-3 per month at ~$600 average = $1,200-$1,800 (lumpy)
- Scraping jobs: 2-4 per month at ~$350 average = $700-$1,400 (lumpy)
- Reporting retainers: 6 clients × $150 = $900 (flat)

Best month: about $4,1
