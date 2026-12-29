# Automation side hustles

# How I Turned Small Automations Into a Side Hustle That Actually Pays

I started building automations because I was lazy about my own work, not because I had a business plan. A friend asked me to clean up a spreadsheet mess once, I used Python and Google Sheets API, charged $200, and realized other people had the same mess. That was the seed.

Here is the exact shape of what I sell, what tools I use, and where the ceiling is.

## The three offers that actually sell

I don't pitch "automation consulting." I pitch three fixed-scope deliverables with fixed prices. Clients buy clarity, not buzzwords.

**1. Lead capture to CRM wiring — $500 flat**
A Typeform or Tally form submits, Zapier (or Make) pushes the row into HubSpot or Pipedrive, tags the lead by source, and sends a Slack message to the sales channel. I deliver it in a day. Most clients have a broken version of this already, so I am really fixing plumbing, not building from scratch.

**2. Invoice + reminder pipeline — $800 flat**
Stripe or QuickBooks invoice created → email sent → if unpaid after 7 days, a follow-up email fires → if unpaid after 14 days, a Slack ping goes to the owner. Built in Make with a Google Sheet as the single source of truth. This one saves clients roughly 4-6 hours per week of chasing.

**3. Report builder — $1,200 to $2,000**
Pull from 2-3 APIs (say, Shopify orders and Google Analytics), aggregate in a Python script or a Make scenario, output a weekly PDF emailed to the team. Clients pay the higher end when they want custom formatting or charts.

## Tools I actually use

- **Make (Integromat)** for anything with branching logic or more than three steps. Its visual router and error handling are better than Zapier's for complex flows.
- **Zapier** for simple one-to-one triggers. Faster to set up, less flexible. I use it when the client is already paying for it.
- **n8n** self-hosted for clients who refuse to pay per-task pricing. I run it on a $5/month VPS. Good for high-volume flows where Zapier would cost $200/month.
- **Python + pandas** for the report builder and any data transformation Make is bad at. I run scripts on cron or trigger them via webhook.
- **Airtable** as a lightweight database when clients want to edit data without touching code.

I stopped using pure no-code for anything touching money. The moment a payment flow breaks silently, the client blames you. Python with explicit error handling and a Slack alert on failure is cheaper than the apology.

## Finding clients

I do not run ads. Three channels, in order of effort:

1. **Existing network, directly.** I message 10 people I know who run small businesses and ask "what do you copy-paste every week?" One in ten becomes a client. Cost: zero.
2. **Upwork, filtered.** I only bid on jobs with budgets above $500 and a clear spec. I skip anything that says "need expert" with no details. I win maybe 1 in 8 bids. The profile took 3 months to get traction.
3. **Productized templates.** I sell a $49 Make scenario template on Gumroad and a $29 Python report template. These don't make real money directly (maybe $300/month combined) but they are a portfolio that clients reference when hiring me.

## Pricing reality

Hourly billing lost me money early. I switched to fixed-scope and my effective hourly rate went from roughly $45 to $110. The trick is scoping ruthlessly: I write a one-page spec, the client signs it, and any change is a new quote. Scope creep is the single biggest threat to this model.

I also charge a $100/month retainer for monitoring. Most clients decline it. The ones who accept it are the ones whose automations break at 2am, and the retainer covers maybe one incident a month. It is not a profit center; it is insurance.

## The honest trade-off

The limitation nobody mentions: you are on call for broken automations forever. An API changes its field name, a client rotates a password, a rate limit hits on a Friday night, and your weekend is gone. I have eaten roughly 15% of my billable hours on unpaid break-fix work in my first year. The fix that actually worked was a monitoring layer: every scenario sends a heartbeat to a simple uptime check, and failures page me via email. That cut the "I didn't know it broke" incidents by about 80%, but it did not eliminate them.

If you want passive income, this is not it. If you want $1,500-$4,000 a month of real, billable, repeatable work that you can do in 15-20 hours a week, this is one of the cleaner paths I have found. The ceiling is low because you are selling your own hands. The escape hatch is packaging: turn the three offers into documented, sellable templates and license them. I am not there yet, but the clients who bought my work first are the ones who will buy the packaged version later.
