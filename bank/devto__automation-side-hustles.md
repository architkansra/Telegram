# Automation side hustles

# How I Built Three Automation Side Hustles That Pay My Mortgage

I didn't set out to build a portfolio of automated income streams. I just got tired of doing the same repetitive tasks for clients who kept asking for the same things.

Six years ago, I was a freelance developer charging $75/hour for custom WordPress builds. The work was fine. The problem was that every new project meant starting from zero—same client onboarding, same plugin configurations, same deployment checklists. I was trading time for money with no leverage.

Today, three automated systems generate roughly $4,200/month combined. They require about six hours of maintenance per month. Here's exactly how each one works, what it cost to build, and the trade-offs nobody talks about.

---

## Hustle #1: Automated SEO Content Brief Generator

**Monthly revenue:** ~$1,800  
**Build time:** 3 weeks  
**Tech stack:** Python, OpenAI API, Airtable, Make (formerly Integromat)  
**Ongoing cost:** $180/month (API calls + Make operations + Airtable Pro)

### The Problem I Solved

Content agencies waste 40-60% of their writers' time on research and outline creation. I knew this because I ran a small content agency myself for two years. Writers would spend three hours researching a keyword before writing a single word.

### The Solution

A system that takes a target keyword and produces a complete content brief in 90 seconds:

1. **Keyword intake** — Client submits keyword via Airtable form
2. **SERP analysis** — Python script scrapes top 10 results, extracts headings, word counts, common questions
3. **Intent classification** — GPT-4 categorizes search intent (informational, commercial, transactional)
4. **Outline generation** — GPT-4 creates detailed outline with H2s, H3s, target word counts per section, internal link suggestions, and "people also ask" questions
5. **Delivery** — Brief lands in client's Airtable base and Google Doc automatically

### The Numbers

- **50 briefs/month** at $36 each = $1,800
- **Cost per brief:** $3.60 (API + compute)
- **Margin:** 90%
- **Clients:** 3 agencies on monthly retainer, 12 one-off buyers

### The Honest Trade-off

**Quality variance.** About 1 in 15 briefs needs human correction—usually when the SERP has mixed intent (e.g., "best CRM" returns both comparison articles and vendor landing pages). I built a "flag for review" trigger when GPT's confidence score drops below 0.82, but it still slips through. I spend 2-3 hours/month fixing briefs manually.

---

## Hustle #2: E-commerce Product Description Pipeline

**Monthly revenue:** ~$1,400  
**Build time:** 5 weeks  
**Tech stack:** Node.js, Shopify Admin API, Google Vision API, PostgreSQL, Railway  
**Ongoing cost:** $95/month (hosting + API + database)

### The Problem I Solved

Shopify store owners with 500+ SKUs have terrible product descriptions. Manufacturer copy is duplicate content. Writing unique descriptions at $15-25 each doesn't scale.

### The Solution

Bulk product description generation that actually understands the product:

1. **Import** — Store owner connects Shopify store via OAuth
2. **Image analysis** — Google Vision API extracts visual attributes (color, material, style, use case) from product photos
3. **Attribute merging** — Combines vision data with existing Shopify fields (title, vendor, type, tags, variants)
4. **Generation** — Fine-tuned GPT-3.5-turbo writes 150-200 word descriptions optimized for conversion, not just SEO
5. **Review queue** — Descriptions stage in admin dashboard for one-click approve/edit/reject
6. **Push** — Approved descriptions write back to Shopify via Admin API

### The Numbers

- **7 active stores** averaging 200 descriptions/month each
- **Pricing:** $0.70/description via monthly subscription ($199/mo for up to 300 descriptions)
- **Cost per description:** $0.08 (API + compute)
- **Margin:** 89%

### The Honest Trade-off

**Platform risk.** This entire business depends on Shopify's API terms. They've deprecated endpoints before (2022 REST Admin API sunset gave 18 months notice—I had 6 weeks to migrate). I maintain a parallel WooCommerce implementation that's 80% complete, just in case. That's dead code until it isn't.

---

## Hustle #3: Lead Enrichment & Outreach Sequencer

**Monthly revenue:** ~$1,000  
**Build time:** 4 weeks  
**Tech stack:** TypeScript, Apify, Hunter.io API, Supabase, Resend, n8n  
**Ongoing cost:** $120/month (Apify + Hunter + Resend + Supabase Pro)

### The Problem I Solved

B2B sales teams spend 60% of their time finding contact info and writing first-touch emails. The other 40% is follow-up—which they forget to send.

### The Solution

End-to-end cold outreach automation with a human-in-the-loop checkpoint:

1. **ICP input** — Client defines ideal customer profile (industry, company size, role, geography)
2. **Company discovery** — Apify actors scrape LinkedIn Sales Navigator / Apollo / Crunchbase for matching companies
3. **Contact finding** — Hunter.io finds verified emails for target roles at those companies
4. **Enrichment** — Pulls company news, funding rounds, tech stack (BuiltWith), recent hires
5. **Email generation** — GPT-4 writes personalized first-touch + 3 follow-ups using enrichment data
6. **Review queue** — Client approves/rejects/edits in n8n dashboard
7. **Sending** — Resend handles delivery with proper warming, unsubscribe, bounce handling
8. **Reply detection** — Webhook pauses sequence on reply; notifies client in Slack

### The Numbers

- **4 clients** on $250/month retainer (includes 500 leads + 2,000 emails)
- **Cost per client/month:** ~$30 (API + email volume)
- **Margin:** 88%
- **Client results:** 12-18% reply rate, 2-4 booked calls/month per client

### The Hon
