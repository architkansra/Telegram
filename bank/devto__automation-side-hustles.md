# Automation side hustles

# I Built a $1,200/Month Automation Side Hustle in 6 Hours a Week — Here's the Actual Setup

Six months ago I had a full-time job and a pile of unpaid freelance invoices I never followed up on. I fixed the second problem by writing a 40-line Python script that scraped my inbox, matched invoice numbers, and sent polite follow-up emails. That script saved me about eight hours a month. Then a friend asked me to build the same thing for his consulting business. Then his friend asked. That's when I realized the automation itself was the product.

This article is about the side hustle I run on evenings and weekends: building small automations for small businesses that have repetitive admin work but no budget for a full-time developer.

## What I Actually Sell

I don't sell "AI solutions" or "digital transformation." I sell specific, boring, repeatable tasks:

- Following up on unpaid invoices (email + Stripe reconciliation)
- Moving form submissions into a CRM (Typeform → HubSpot, usually)
- Daily Slack summaries of new support tickets
- Renaming and filing incoming receipts into folders by vendor

Each one is a discrete job. I price them between $150 and $400 as a flat fee, plus $20–$40/month for hosting and monitoring. A typical week: two new builds, a few monthly retainers, maybe one bug fix.

## The Stack I Use

I deliberately keep it small. Every new tool is a liability at 9pm on a Sunday.

- **n8n** (self-hosted on a $5 VPS) for most workflows. It's visual, clients can read it, and I can export JSON backups.
- **Python 3.11** with `requests`, `beautifulsoup4`, and `playwright` for anything n8n can't do — scraping, PDF parsing, anything with a login wall.
- **Supabase** for storing state when a workflow needs to remember something across runs.
- **Stripe** for billing the retainers. Yes, I eat my own dog food — my own invoice follow-up script runs on my own Stripe account.
- **Uptime Kuma** to alert me on Telegram when a workflow silently fails.

I tried Zapier first. It's great until you hit a task that needs a loop or conditional branching, and then you're paying $50/month for a Zap that could be a $5 VPS. n8n's self-hosted tier is free; the only cost is the server.

## How a Build Actually Goes

A concrete example. A landscaping company wanted every new lead from their website form to land in their CRM with the lead's city auto-filled from their address, plus a Slack ping if the lead was within 15 miles of their office.

1. I cloned their form webhook URL and replayed real submissions locally with `curl`.
2. Wrote a small Python step using the Google Maps geocoding API to resolve city + distance. Cost: about $0.005 per lead.
3. Built the n8n workflow: webhook → geocode → IF node (distance ≤ 15) → CRM create → Slack message.
4. Added a dead-letter queue: if the geocoding API fails, the lead still gets created in the CRM with a "needs review" tag, and I get a Telegram alert.
5. Tested with 30 real submissions I anonymized from their database.
6. Deployed, watched it run for a week, fixed two edge cases (a lead with no street number, an international address).

Total time: about 5 hours spread over four evenings. Billed $350. They pay $30/month for hosting.

## Finding Clients

I don't do cold outreach. Every client came from one of three channels:

1. **My own network.** I told ten friends what I did. Two of them knew someone. That's still my best channel.
2. **A single portfolio page** listing three anonymized case studies with before/after screenshots of the n8n canvas. No fancy site. Just a Notion page with a Cal.com link.
3. **Reddit and niche forums**, answering specific "how do I automate X" questions with actual code, not pitches. I leave a link to the portfolio page in my profile. Roughly one inbound lead per month from this.

I tried Upwork. The rates there compete with offshore dev shops and the clients want fixed-price everything. I stopped after two bad experiences.

## Pricing That Doesn't Backfire

Flat fees only. Hourly billing attracts clients who want to micromanage and punishes me for getting faster. My rule of thumb: estimate hours, multiply by $75, round to the nearest $50. If a job would price above $500, I split it into phases and price each phase separately. Clients prefer "Phase 1: $300" over "the whole thing: $900."

The monthly retainer covers hosting, monitoring, and one small change per month. I cap changes at "under an hour of work" — if it's bigger, it's a new quote.

## The Honest Limitation

Here's the trade-off nobody tells you: **you become the on-call engineer for every workflow you ship.** APIs change, tokens expire, a client updates their CRM and breaks a field mapping. I spend roughly 20% of my hustle hours on maintenance, not new builds. If you bill purely on new work and ignore maintenance, your reputation dies in about three months. The retainer model exists specifically to make maintenance sustainable, and even then, a week where three clients' workflows break at once will ruin your weekend.

If I were starting over, I'd write a "breakage budget" into every quote: "Includes 2 hours of fixes in the first 30 days." That sets expectations and protects me.

## Where to Start This Weekend

1. Pick one repetitive task you do yourself. Build it for yourself first. Make it work for a month.
2. Write down the steps as if explaining to a smart non-technical friend. That document becomes your sales page.
3. Show it to five people you know who run small businesses. Ask: "Would $200 be worth it to never do this again?"
4. If two say yes, build it for them at a discount in exchange for a testimonial and a screen recording of the workflow running.

That's it. No course, no certification, no "automation agency" branding. Just boring scripts that save people boring hours, billed at a price that makes both sides happy.
