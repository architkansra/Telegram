# Automation side hustles

# How I Built Three Automation Side Hustles That Pay My Rent

I didn't set out to build a portfolio of automation income. I started because I was tired of doing the same repetitive tasks for clients who kept asking for the same things over and over.

Three years later, three distinct automation systems cover my rent and utilities. Here's exactly how each one works, what it earns, and the trade-offs nobody talks about.

---

## Hustle 1: E-commerce Product Feed Management

**Monthly revenue:** $1,200–$1,800  
**Time investment:** 3–5 hours/month maintenance  
**Stack:** Python, Google Sheets API, Shopify Admin API, cron on a $5 DigitalOcean droplet

### The problem
Small Shopify merchants (typically $50K–$500K/year revenue) can't afford enterprise PIM systems. They manage 200–2,000 SKUs across Shopify, Google Merchant Center, Facebook Catalog, and sometimes Amazon. They update prices, inventory, and descriptions manually in spreadsheets, then copy-paste into each platform. Errors cost them sales and ad spend.

### The solution
I built a sync engine that reads a master Google Sheet (their source of truth), validates required fields, transforms data for each platform's schema, and pushes updates via API. The sheet has columns like `handle`, `title`, `price`, `compare_at_price`, `inventory_qty`, `google_product_category`, `facebook_product_category`, `description_html`, `image_urls` (pipe-delimited).

A scheduled job runs every 6 hours. It diffs the sheet against last successful push, only updating changed rows. Failed rows get logged to a separate "errors" tab with the API response code and message. Merchants fix the sheet, next run picks it up.

### Pricing model
$297/month per store for up to 2,000 SKUs. $97/month for each additional 1,000 SKUs. Setup fee: $1,500 (covers onboarding, sheet template customization, initial QA, 30 days support).

### Client acquisition
Cold email to stores running Google Shopping ads with disapproved products. I use BuiltWith to find Shopify stores, cross-reference with Google Ads Transparency Center to see active Shopping campaigns, then check their Merchant Center diagnostics via a public endpoint trick. Response rate: ~3%. Close rate: ~40% of replies.

### The honest trade-off
**Platform API changes break things silently.** Shopify's 2023-07 API version deprecated `collects` endpoints. Google Merchant Center added required `gtin` field for certain categories. Facebook Catalog changed image aspect ratio requirements. Each change costs 4–8 hours of debugging and client communication. I budget 15% of revenue for this maintenance tax.

---

## Hustle 2: Lead Enrichment for B2B Agencies

**Monthly revenue:** $800–$1,400  
**Time investment:** 2 hours/month  
**Stack:** Node.js, Apollo.io API, Hunter.io API, Clearbit enrichment, Airtable as UI, hosted on Railway ($20/month)

### The problem
Outbound agencies send 5,000–50,000 cold emails/month. Their lists have names and company domains but missing: verified work email, phone, LinkedIn URL, company size, tech stack, funding stage. Manual enrichment at $0.10–$0.30/record adds up fast. They also need deduplication against their CRM.

### The solution
Agencies drop a CSV in a shared Airtable base. A webhook triggers enrichment: Apollo for email/phone/LinkedIn, Hunter for email verification, Clearbit for company firmographics/tech stack. Results write back to Airtable with confidence scores. Records below 80% email confidence get flagged for manual review.

Deduplication runs against their HubSpot/Salesforce via API — checks email and domain. New records get a "ready_to_import" view. They one-click sync to CRM.

### Pricing model
$0.08/record enriched, minimum $300/month. Includes 10,000 API calls across all providers. Overage: $0.012/call. Setup: $800 (field mapping, CRM connection, test run).

### Client acquisition
Partnered with 3 outbound agencies as their "enrichment layer." They white-label it to their clients. I get volume; they get margin. No direct marketing needed.

### The honest trade-off
**Data quality varies wildly by industry.** SaaS companies: 90%+ email match rate. Construction, manufacturing, local services: 35–45%. Agencies serving those verticals complain about "bad data" even though the enrichment providers simply don't have coverage. I've lost two agency partners over this. Now I screen verticals during sales calls and set expectations in writing.

---

## Hustle 3: Content Repurposing Pipeline for Creators

**Monthly revenue:** $600–$1,100  
**Time investment:** 4–6 hours/month  
**Stack:** Python, Whisper (local), GPT-4o API, FFmpeg, AssemblyAI for speaker diarization, Notion API, hosted on a Hetzner CX22 (€5.83/month)

### The problem
Creators with 10K–500K followers produce long-form content (podcasts, YouTube, streams) but struggle to consistently repurpose into Shorts, Reels, TikToks, LinkedIn posts, newsletters, blog posts. They hire editors at $2,000–$5,000/month or do it inconsistently themselves.

### The solution
Creator drops raw video/audio in a Google Drive folder. Pipeline:
1. Whisper (large-v3) transcribes locally — no API costs, runs on GPU instance I spin up per job
2. GPT-4o segments transcript into "viral chunks" (15–60 seconds) with timestamps, titles, hook scores
3. FFmpeg cuts clips, adds captions (burned in), resizes to 9:16 and 1:1
4. GPT-4o writes: LinkedIn post, Twitter thread, newsletter blurb, blog outline, 5 Shorts titles/descriptions/hashtags
5. Everything lands in a Notion database with status fields: `ready_for_review`, `approved`, `scheduled`, `published`

Creator or their VA reviews in Notion, clicks "approve," Zapier pushes to Buffer/Later/Hootsuite.

### Pricing model
$400/month for up to 4 hours source content. $100/hour additional. Includes 20 clips + all written assets
