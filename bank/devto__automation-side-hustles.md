# Automation side hustles

# I Built Three Automation Side Hustles. Here's What Actually Paid.

I've run three automation side hustles built on the same core idea: take a repetitive, low-value task that a small business does by hand, replace it with a workflow, and charge for both the build and the upkeep. Combined they land around $900 a month. Not life-changing money, but predictable, and the work is mostly done before the client ever pays.

Here's what each one looks like and what I'd do differently.

## Offer 1: Lead routing for local service businesses

A plumber or HVAC shop gets leads from their website, Google, and maybe a Facebook page, and someone manually copies them into a CRM or spreadsheet. I replaced that.

**The flow:**
- Scrape and normalize leads from the client's web form, Google Business messages, and a shared inbox
- Enrich with email and company data
- Deduplicate against the existing CRM
- Push a clean record into HubSpot or Pipedrive and ping the owner on Slack

**Stack:** n8n (self-hosted), Apify for scraping, Hunter for email enrichment, Postgres for dedup state.

**Pricing:** $300 setup + $75/month.

**Effort:** About six hours to build the first one, roughly thirty minutes a month to babysit after that.

The first client came from a cold email with a two-minute Loom showing their actual lead form dumping data into a spreadsheet. That demo did more selling than any copy I've written.

## Offer 2: Receipt and expense sync for freelancers

Freelancers hate categorizing expenses. I built a pipeline that reads receipts and creates categorized rows in their accounting tool.

**The flow:**
- Client forwards receipt emails to a dedicated inbox, or drops photos into a shared folder
- OCR extracts vendor, amount, date, and line items
- A rules layer maps categories (software, meals, travel, equipment)
- Rows are created in QuickBooks or Wave, with the original image attached

**Stack:** Python for the OCR glue (Tesseract locally, Google Vision when accuracy mattered), n8n for orchestration, Airtable as a review queue before final sync.

**Pricing:** $200 setup + $40/month.

**Effort:** The OCR was 80% of the work. Handwritten receipts and faded thermal paper are still genuinely hard. I now tell clients up front that anything under a confidence threshold lands in a manual review queue instead of being auto-categorized.

## Offer 3: Content repurposing for solo creators

A creator writes one long post a week. I turn it into a week of social drafts.

**The flow:**
- RSS feed triggers on new post
- Extract key points, generate five to seven short posts and three quote graphics
- Drop everything into a Buffer queue as drafts, never auto-published
- Creator approves or edits in ten minutes

**Stack:** n8n, an LLM API for drafting, Buffer's API for scheduling, a simple prompt template stored in a repo so I can version it.

**Pricing:** $150/month, no setup fee, because the build is maybe two hours once the template exists.

**Effort:** Low to build, moderate to maintain. The drafts need taste, and taste drifts. I re-tune the prompt every few weeks based on what the client actually approves.

## How I actually got clients

Cold outreach with proof, not promises. The sequence that worked:

1. Find a business with an obvious manual bottleneck (public reviews mentioning "we're behind on leads," a clunky contact form, a job posting for a part-time admin).
2. Build a tiny working demo against their real data or a close proxy.
3. Record a two-minute Loom walking through it.
4. Send fifty emails.
