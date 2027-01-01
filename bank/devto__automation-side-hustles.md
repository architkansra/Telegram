# Automation side hustles

# How I Built a $2,300/Month Automation Side Hustle Without Writing Code for Clients

I started selling automation setups three years ago because I was tired of watching small businesses manually copy data between spreadsheets, CRMs, and email tools. The pitch was simple: I'd build workflows that run themselves, and they'd pay me a one-time setup fee plus a small monthly retainer for maintenance.

Here's the actual breakdown of what works, what doesn't, and the numbers behind it.

## The Service Model That Actually Sells

I don't sell "automation consulting." I sell specific, packaged outcomes:

**Package A — Lead Capture to CRM ($497 setup + $97/mo)**
- Webform → Zapier/Make → Airtable/Google Sheets → HubSpot/Pipedrive
- Includes duplicate checking, lead scoring tags, and Slack notifications
- 2-3 hours build time once you have the template

**Package B — E-commerce Order Processing ($797 setup + $147/mo)**
- Shopify/WooCommerce → Google Sheets → Invoice generation → Email confirmation → Inventory sync
- Handles refunds, partial fulfillments, and backorder notifications
- 4-5 hours build time

**Package C — Content Repurposing Pipeline ($697 setup + $127/mo)**
- Notion database → Make → ChatGPT API → Buffer/Later → Analytics back to Notion
- One blog post becomes 8-12 social posts across platforms
- 3-4 hours build time

I've built 47 of these across 31 clients. Average client lifetime value: $3,840 over 18 months.

## The Tool Stack I Actually Use

After testing everything, this is what stays in rotation:

**Make (formerly Integromat)** — My primary engine. Visual builder, error handling that makes sense, and the HTTP module handles weird APIs that Zapier chokes on. $29/mo covers most client workloads.

**Airtable** — Functions as both database and client-facing dashboard. I build interfaces so clients can see their automation running without touching the backend. $20/seat/mo.

**Zapier** — Only when a client already has it or needs an app Make doesn't support natively. Their paths feature is weaker than Make's routers.

**n8n (self-hosted)** — For clients with data privacy requirements or high volume. Runs on a $12/mo DigitalOcean droplet. Steeper learning curve but zero per-execution costs.

**ChatGPT API / Claude API** — For content transformation, classification, and extraction tasks. Costs pennies per thousand operations.

## The Client Acquisition Loop

Cold outreach doesn't work for this. What does:

1. **Niche Facebook groups** — "Shopify Store Owners Doing $10K-100K/mo" type groups. I answer automation questions for free. When someone posts "how do I automatically...", I reply with a 3-step manual workaround and add "or I can build this to run hands-free for $X."

2. **Upwork with a twist** — I don't bid on automation jobs. I bid on "data entry" and "virtual assistant" jobs with a proposal: "You're posting this as ongoing work. I can automate it for a one-time fee. Here's a Loom video showing how it would work."

3. **Referral commission** — Every client gets a unique referral link. 20% of first-year revenue from referred clients, paid quarterly. 34% of my clients come this way.

## Pricing Psychology That Works

I used to charge hourly. Bad move. Clients optimize for speed, not quality.

Now I anchor with a "manual cost" calculation:
- "Right now this takes your VA 6 hours/week at $18/hr = $5,616/year"
- "My setup is $797 + $147/mo = $2,561 year one"
- "You break even in month 5"

I show this in a one-page PDF. Close rate jumped from 22% to 41%.

## The Honest Limitation

**Maintenance scope creep is real.**

Clients will ask: "Can you also make it notify our warehouse?" "Can the Slack message include the customer's lifetime value?" "Can we add a third email variant?"

My contract now includes: "Two logic changes per quarter included. Additional changes at $150/hr, minimum 1 hour." Without this boundary, the $147/mo retainer becomes negative margin fast. I learned this after three clients where I was effectively working for $12/hr on "quick tweaks."

## One Workflow Template You Can Steal

This is my highest-margin build: **Form Submission → Enrichment → Scored Lead → Assigned Rep**

```
Trigger: Typeform/Webflow/JotForm submission
→ HTTP: Clearbit/Apollo enrichment (company size, tech stack, role)
→ Router: 
   Path A (ICP match): Create HubSpot deal, assign to rep via round-robin, Slack #sales-alerts
   Path B (non-ICP): Tag as "nurture," add to ActiveCampaign sequence, log to Airtable
→ Webhook response: Return lead score to form for instant "thanks, [rep] will contact you" message
```

Build time: 90 minutes with my template. Sell price: $497 + $97/mo. API costs: ~$0.03 per lead.

---

The market isn't saturated. Most businesses still have someone manually copying CSV files every Friday. They don't need AI agents — they need reliable pipes between the tools they already pay for.
