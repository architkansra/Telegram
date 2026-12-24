# Automation side hustles

# I Run Three Automation Side Hustles. Here's What Actually Pays.

I did not plan to sell automation. I built a Zapier flow to stop manually copying leads from a contact form into a spreadsheet, posted a screenshot in a small business forum, and someone asked if I could build the same thing for them. That first invoice was $250. Three years later, I run three small automation services on the side of my day job, and they cover my rent in a mid-cost city.

This is not a "make $10k a month" story. It is a working practitioner's breakdown of what actually pays, what tooling I use, what I charge, and the part that quietly eats your evenings.

## The three services that pay

**1. Lead routing for small B2B teams — $300–$800 build, $40–$80/month upkeep**

A typical client: a 4–15 person agency or consultancy with leads arriving from a website form, a Calendly link, and a shared inbox. Their problem is not "no leads." It is leads dying in DMs and spreadsheets.

I build one flow: form submission → enrichment (Clearbit or a cheap Apollo lookup) → create or update record in their CRM (usually HubSpot free tier or Airtable) → Slack notification to the right owner based on territory or service type → follow-up email queued in their sender. Build time: 6–10 hours. Client understands the value in one sentence, which makes selling easy.

**2. E-commerce inventory sync — $500–$1,200 build, $75–$150/month upkeep**

Shopify store plus a wholesale supplier's CSV feed or a second sales channel. The pain point is overselling: a product sells out on Shopify but the wholesale portal still shows stock, or vice versa. I build a scheduled sync that pulls both sources every 15 minutes, reconciles quantities, and writes a delta back. Tools: n8n self-hosted on a $5 VPS, plus the Shopify API. This one has the highest retention because the moment it stops working, the client loses money visibly.

**3. Reporting and data pulls for non-technical founders — $200–$450 per report, often recurring**

Founders who live in Stripe, GA4, and a spreadsheet but cannot write SQL. I deliver a scheduled export: nightly CSV to Google Sheets, or a weekly PDF summary emailed to them. Python with `requests`, `pandas`, and a cron job on the same VPS. Low glamour, high renewal rate, because the alternative for them is hiring a part-time analyst.

## The stack I actually use

I own these, not because they are the best in every dimension, but because I have debugged them at 11pm:

- **Make.com** for client-facing builds where someone else may need to edit the flow later. Visual, cheap enough at small volume, clients can be taught to read it.
- **n8n self-hosted** for anything with volume, custom logic, or sensitive data. One $5 VPS runs all my clients' flows with headroom.
- **Python + cron** for anything Make or n8n handle poorly: multi-step calculations, PDF generation, large CSV processing.
- **Airtable** as the lightweight CRM/database for clients who do not have one.
- **Apify** for scraping when a client's vendor has no API. I charge extra for this because scrapers break.

I deliberately do not use Zapier for client work. The task pricing becomes painful once a flow runs more than a few hundred times a month, and clients blame me for the bill.

## Pricing that does not bite me

Three rules I learned the hard way:

1. **Flat fee per workflow, never hourly.** Hourly invites "can you just add one more field" forever. A flat fee forces me to scope precisely and protects the client from surprise.
2. **Monthly upkeep is mandatory, not optional.** $40–$150/month buys them monitoring, error alerts to me, and two small tweaks. It is also the line between "freelancer who built a thing" and "vendor they keep paying."
3. **Charge for discovery separately.** $75–$150 for a 90-minute call where I map their process and write a one-page spec. If they do not want to pay for that, they will not pay for the build.

## The
