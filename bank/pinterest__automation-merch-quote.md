# Automation merch quote

# How I Built a Quote-to-Merch Pipeline That Runs While I Sleep

The first time I sold a shirt with a quote I didn't write, I made $3.47 profit. The margin was thin because I'd paid a designer $15 for a single typography layout. That was the moment I decided to automate the entire quote-to-merch workflow.

## The System Architecture

I run three connected automations:

**1. Quote Harvesting** — A Python script pulls from three public domain sources (Project Gutenberg, Wikiquote, and a curated CSV of 12,000+ verified public domain quotes). It filters by character count (under 160 chars for readable merch), removes duplicates via fuzzy matching, and tags each with theme keywords using spaCy's NER model.

**2. Design Generation** — A Node.js worker pulls approved quotes from Airtable, then hits the Printful API with pre-tested layout templates. I maintain 47 templates across 5 product types (tees, mugs, posters, totes, phone cases). Each template defines font pairings, text wrapping rules, and safe zones. The worker generates 200-300 variants per batch run.

**3. Listing Deployment** — Another worker pushes successful mockups to Etsy and Shopify via their APIs. It writes SEO titles using a template: `[Quote] - [Author] | [Theme] Quote [Product Type] | Gift for [Occasion]`. Tags pull from a master keyword list I refined over 18 months of search data.

## Concrete Numbers

- **Setup cost**: $0 (all APIs free tier, self-hosted on Railway $5/month)
- **Time to first automated sale**: 11 days after deployment
- **Current catalog**: 2,847 live listings across 2 shops
- **Monthly revenue**: $340-520 (highly seasonal, Q4 doubles)
- **Maintenance**: 2-3 hours/month reviewing rejected designs, updating keyword list

## The Tool Stack

| Layer | Tool | Why |
|-------|------|-----|
| Orchestration | n8n (self-hosted) | Visual debugging, retry logic, webhook triggers |
| Quote DB | Airtable (free tier) | Human review interface, formula fields for filtering |
| Design API | Printful | Reliable mockups, no inventory risk |
| Marketplaces | Etsy API, Shopify Admin API | Where the buyers are |
| Monitoring | Healthchecks.io + Slack | Silent failures are the enemy |

## One Honest Limitation

**Quality control doesn't scale automatically.** The system generates technically valid designs, but 12-18% come out visually awkward—text too close to edges, awkward line breaks, font weight clashes with the quote's tone. I still manually approve every batch before deployment. Tried training a CLIP-based aesthetic scorer; false positive rate stayed above 22%. Human eyes catch what metrics miss.

## What I'd Do Differently

Start with one product type (tees) and one marketplace (Etsy). I built for five products and two shops simultaneously. The complexity tax delayed first revenue by three weeks. Narrow scope, prove the loop, then expand.
