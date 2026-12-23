# Automation side hustles

# I Made $1,200/Month Automating Other People's Boring Work

I want to be honest upfront: this isn't passive income. It's leveraged income. There's a difference, and if you skip that distinction you'll waste three months building something that dies when you stop touching it.

## What an "automation side hustle" actually is

It's not writing Python scripts for clients. It's not building custom SaaS. It's connecting tools that already exist — CRMs, form builders, email platforms, spreadsheets — so that data moves without a human copy-pasting it.

The clients are small businesses. Dentists, real estate agents, e-commerce stores, coaches. They have 5–50 employees, use 8–12 SaaS tools, and none of them talk to each other. Someone is manually entering leads into a spreadsheet, then into a CRM, then into an email tool. That someone usually costs $20–$35/hour and hates their job.

You replace that person with a $50/month Zapier subscription and charge $1,000–$3,000 to set it up.

## My actual stack and pricing

I started with Zapier because the UI is friendly and clients can understand a "Zap." I now use Make for anything complex (branching logic, loops, HTTP calls) because it's cheaper at scale — a scenario that costs me $15/month in Make would run $80–$120 in Zapier tasks.

My pricing structure after 18 months of iteration:

- **Audit + blueprint: $300 flat.** 90-minute call, I map every manual data flow, deliver a Notion doc with the proposed automations and estimated time savings.
- **Implementation: $1,200–$2,500 per workflow.** Priced by complexity, not hours. A simple "form submission → CRM contact + Slack notification" is $1,200. A multi-branch lead routing system with enrichment is $2,500.
- **Maintenance retainer: $200–$400/month.** This is the real business. Tools change APIs, fields get renamed, integrations break. I charge 2 hours/month minimum and bill overage at $125/hour.

Average client: 3 automations built, $4,500 project revenue, $300/month retainer. 6 active clients = $1,800/month recurring. Project work on top of that lands around $1,200/month averaged over the year (it's lumpy — some months $0, some months $4,000).

## Three automations that paid for themselves

**1. Lead ingestion for a real estate team.** They were getting leads from Zillow, Realtor.com, Facebook ads, and their website form. Four sources, four inboxes, one assistant entering everything into Follow Up Boss. I built a Make scenario that catches webhooks from each source, normalizes the fields, deduplicates by phone number using a Google Sheets lookup, and creates the contact with the correct lead source tag. Assistant time: 12 hours/week → 45 minutes/week of spot-checking. Client saves ~$18,000/year in labor. I charged $2,200.

**2. Invoice reconciliation for a small agency.** Stripe payments come in, QuickBooks invoices need matching, and the bookkeeper was doing it manually. I used Zapier + a Google Sheets lookup table to match payment to invoice by customer email + amount, mark the invoice paid, and post a Slack summary. Breaks about once a month on edge cases (partial payments, duplicate emails). That's where the retainer earns its keep.

**3. Content repurposing for a coach.** New YouTube video → transcript via Descript API → GPT-4 drafts 5 tweets, 3 LinkedIn posts, 1 newsletter section → all land in a Notion content calendar for review. This one is the most fragile — I've rewritten the prompt four times and the output quality still drifts. Client knows this and treats it as a first draft, not publish-ready. Charged $1,500.

## The honest limitation

Here's the trade-off nobody mentions: you become on-call infrastructure. When a client's Zap breaks at 9pm because HubSpot renamed a custom property, you get the email. The retainer covers this in theory, but in practice a single broken integration can eat 6 hours of debugging, and you can't easily say "that's out of scope" when the client's sales pipeline is stalled.

The fix isn't better contracts — it's choosing clients whose automations fail gracefully. I now refuse builds where a single failure blocks revenue. If a lead doesn't sync to the CRM for 2 hours, that's recoverable. If an invoice doesn't match, that's recoverable. If an automated payment reminder doesn't fire and a client loses a $50,000 contract — that's my problem, and I don't want that risk for $300/month.

## Getting started in 30 days

1. **Pick one niche.** Not "small businesses" — dentists, or real estate teams, or e-commerce stores. You need to learn the tools they already use so your build time drops from 20 hours to 4.
2. **Build 2–3 automations for free or cheap** for businesses you have access to. A friend's company, your own freelancing admin work. Document them as case studies.
3. **Cold outreach with a specific observation.** Not "I do automation." Instead: "I noticed your website form doesn't connect to your CRM — I can fix that in a day for $1,200 and it'll save your assistant 6 hours/week." Specificity converts.
4. **Charge for the audit first.** The $300 audit filters out tire-kickers and gives you the blueprint before you quote implementation. It also trains you to diagnose fast.
5. **Track your hours on the first 5 builds.** You need to know your real effective hourly rate. My first build took 18 hours and I charged $1,200 —
