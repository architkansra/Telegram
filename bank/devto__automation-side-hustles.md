# Automation side hustles

# How I Built a $2,300/Month Automation Side Hustle Without Writing Code

I've been building automation workflows for small businesses for three years now. The first six months brought in $400 total. Month seven hit $1,100. By month twelve I was clearing $2,300 monthly working maybe ten hours a week.

Here's exactly how it works, what tools I use, and where it breaks down.

## The Business Model

Small businesses have repetitive manual processes they hate but can't afford enterprise solutions for. They'll pay $300–$800 for a one-time build plus $50–$150/month for maintenance. I target three specific niches:

**E-commerce order processing** — Shopify stores moving orders to Google Sheets, then to shipping software, then updating tracking back to Shopify. Average build: 4 hours. Charge: $450 setup + $75/month.

**Lead routing for agencies** — Facebook lead forms → Airtable → Slack notifications → HubSpot. Average build: 3 hours. Charge: $350 setup + $50/month.

**Content repurposing pipelines** — YouTube transcript → blog post → LinkedIn posts → Twitter threads → newsletter. Average build: 5 hours. Charge: $600 setup + $100/month.

## My Stack (Total Cost: $87/month)

| Tool | Purpose | Cost |
|------|---------|------|
| Make (formerly Integromat) | Workflow engine | $29/mo (Core plan) |
| Airtable | Database/logic layer | $20/mo (Pro) |
| Google Workspace | Sheets, Docs, Forms | $12/mo |
| PhantomBuster | Scraping/enrichment | $26/mo (Growth) |

I tried Zapier first. Couldn't justify $73/month for the Team plan when Make handles complex branching and error handling better. The learning curve is steeper — expect 20 hours to get comfortable — but the visual scenario builder pays off fast.

## Finding Clients Without Cold Outreach

I don't do Upwork, Fiverr, or cold email. Three channels work:

**1. Facebook groups for niche business owners** — "Shopify Store Owners," "Real Estate Investors," "Marketing Agency Owners." I answer automation questions for free. When someone posts "I spend 3 hours daily copying orders to my spreadsheet," I DM: "I built a workflow that does this automatically. Happy to show you a Loom video if useful." Conversion rate: ~1 in 4.

**2. Referral flywheel** — Every contract includes: "If you refer someone who signs up, you get one month free maintenance." Three of my twelve current clients came this way.

**3. Template marketplace** — I sell pre-built Make scenarios on Gumroad for $47–$97. Buyers often hire me to customize. Passive income: ~$300/month. Also builds credibility.

## A Real Project Walkthrough

**Client:** Mid-size Amazon FBA seller (2,000 orders/month)

**Problem:** Manual process — download Amazon orders CSV → upload to ShipStation → print labels → copy tracking numbers back to Amazon → update inventory spreadsheet. Two hours daily.

**Solution:** Make scenario triggered by Amazon SP-API (required developer approval, took 3 weeks). Pulls new orders every 15 minutes → creates ShipStation orders via API → polls for tracking → updates Amazon → adjusts Airtable inventory base.

**Build time:** 18 hours over two weeks (API docs are painful).

**Pricing:** $800 setup + $150/month maintenance.

**Maintenance reality:** Amazon changes API fields quarterly. ShipStation updates break webhooks twice a year. I spend ~2 hours/month fixing things. That's the honest trade-off: **maintenance is not passive.** Budget 10–15% of setup fee monthly for ongoing fixes.

## The Limitation Nobody Talks About

You're selling reliability, not automation. When a client's workflow breaks at 11 PM on Black Friday, they text you. I've had three "emergency" incidents in three years. Two were API changes I should have monitored. One was a Make platform outage.

I now charge a $200/month "priority support" add-on for 4-hour response SLA. Two clients bought it. The rest accept next-business-day fixes.

## Numbers After 36 Months

- **12 active retainer clients** ($50–$150/mo each)
- **$2,300/month recurring** (maintenance + priority support)
- **$1,100/month average** from new builds (lumpy — some months $0, some $3,500)
- **~10 hours/week** active work (builds + maintenance + sales)
- **$87/month tool costs** (fixed regardless of client count)

## What I'd Do Differently

Start with one niche. I spread across three for the first year and had to relearn each domain's quirks. Pick one — e-commerce, agencies, or creators — and own the workflow patterns cold.

Also: document everything in Notion from day one. My first five clients have zero documentation. When I get hit by a bus (or take a vacation), those workflows are black boxes.

## Getting Started This Weekend

1. **Pick your niche** — Where do you already understand the business logic?
2. **Build three portfolio pieces** — Use free tiers. Document with Loom videos.
3. **Join five Facebook groups** — Answer questions daily for two weeks.
4. **Post one case study** — "How I saved [niche] owner 10 hours/week" on LinkedIn.
5. **Quote your first project at $350** — Undercharge deliberately. Get the testimonial.

The market isn't saturated. Most "automation experts" sell courses, not implementations. Businesses need someone who'll actually build and maintain the thing.

---

*Questions? Drop them below. I'll answer what I can without giving away specific client configs.*
