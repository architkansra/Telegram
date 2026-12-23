# Automation side hustles

# How I Built Three Automation Side Hustles That Actually Pay the Bills

I started my first automation side hustle in a cramped apartment with a $200 laptop and zero clients. Three years later, the combined revenue covers my mortgage. Here's exactly what worked, what didn't, and the numbers behind each.

## The First Hustle: Lead Enrichment for Agencies

**What it does:** Takes a CSV of company domains, enriches each with employee count, tech stack, funding history, and verified decision-maker emails, then outputs a scored spreadsheet.

**Stack:** Python, Clearbit API, Hunter.io API, Google Sheets API, hosted on Railway ($5/month).

**Time to first dollar:** 6 weeks. First client paid $300 for a one-time enrichment of 2,000 leads.

**Pricing model:** $0.15 per enriched lead, minimum $150. Average project: 3,000–8,000 leads ($450–$1,200).

**Monthly revenue now:** $2,800–$4,200 from 4–6 recurring agency clients.

**The hard part:** Clearbit's rate limits (600 requests/minute) meant I had to build a queue with exponential backoff. First version crashed on lists over 5,000 rows. Rewrote it with Redis Queue and a worker pool—now handles 50,000 rows overnight.

**Client acquisition:** Cold emailed 200 agency founders using a template that referenced their specific portfolio companies. 12 replies, 4 meetings, 2 signed. Still use the same template.

## The Second Hustle: Competitor Price Monitoring for E-commerce Brands

**What it does:** Scrapes 50–200 competitor SKUs daily, detects price changes >3%, alerts via Slack/email, and logs historical trends in a dashboard.

**Stack:** Node.js, Puppeteer (headless Chrome), PostgreSQL on Supabase, frontend in Next.js on Vercel.

**Time to first dollar:** 11 weeks. First client was a DTC skincare brand paying $400/month.

**Pricing model:** $199/month for up to 100 SKUs, $349/month for up to 500 SKUs, custom above that.

**Monthly revenue now:** $3,600 from 9 clients (mix of $199 and $349 plans).

**The hard part:** Anti-bot protection. Target sites rotate Cloudflare, Akamai, and custom fingerprinting. I burn through ~$200/month in residential proxies (Smartproxy) and still lose 15–20% of SKUs weekly. Maintenance eats 4–6 hours every Sunday.

**Client acquisition:** Scraped Shopify stores using BuiltWith, filtered for 50–500 SKUs, found decision-makers on LinkedIn. 300 outreach messages, 18 demos, 9 closed.

## The Third Hustle: Invoice Processing for Bookkeepers

**What it does:** Bookkeepers forward PDF invoices to a dedicated email. System extracts vendor, date, line items, tax, totals, categorizes by chart of accounts, pushes to QuickBooks Online via API.

**Stack:** Python, AWS Textract (OCR), GPT-4o-mini for line-item parsing, QuickBooks OAuth2, hosted on Fly.io ($15/month).

**Time to first dollar:** 14 weeks. First client: a bookkeeping firm with 12 clients, $600/month.

**Pricing model:** $0.85 per invoice processed, volume tiers at 500+/month ($0.65) and 2,000+/month ($0.50).

**Monthly revenue now:** $4,100 from 3 bookkeeping firms (combined ~5,800 invoices/month).

**The hard part:** OCR accuracy on crumpled receipts and handwritten notes. Textract hits ~94% field accuracy on clean PDFs, drops to ~78% on phone photos. Built a human-in-the-loop review queue—flags low-confidence extractions for the bookkeeper to verify. Adds 2 minutes per flagged invoice but prevents QuickBooks disasters.

**Client acquisition:** Partnered with a QuickBooks ProAdvisor who refers me. She gets 10% revenue share for first year. Zero cold outreach needed.

## The Honest Trade-off Nobody Talks About

**Maintenance debt compounds faster than revenue.**

I spend 12–15 hours weekly just keeping these running: rotating proxies, updating selectors when target sites redesign, handling API deprecations (Hunter.io v1→v2 cost me a weekend), renewing SSL certs, debugging failed webhooks.

The "passive income" narrative is a lie. These are small software businesses with real operational burden. If I stop working for three weeks, revenue drops 40% as clients churn from broken enrichments or missed price alerts.

**What I'd do differently:** Build one platform with shared infrastructure (auth, billing, monitoring, alerting) instead of three separate codebases. The duplication costs me ~6 hours/week in context switching and repeated fixes.

## Numbers Summary

| Hustle | Monthly Revenue | Monthly Costs | Net | Hours/Week Maintenance |
|--------|----------------|---------------|-----|------------------------|
| Lead Enrichment | $3,500 avg | $180 | $3,320 | 3–4 |
| Price Monitoring | $3,600 | $420 | $3,180 | 5–6 |
| Invoice Processing | $4,100 | $280 | $3,820 | 4–5 |
| **Total** | **$11,200** | **$880** | **$10,320** | **12–15** |

## If You're Starting Today

1. **Pick one painful, repetitive workflow** you've personally done for a client or employer. Not "what could I automate" but "what have I automated manually at least 20 times."

2. **Charge per unit of value delivered** (per lead, per SKU, per invoice)—not hourly. Clients understand ROI instantly.

3. **Build the minimum viable automation** that handles the 80% case. Add human review for the 20% edge cases. Don't chase 100% automation.

4. **Get one paying customer before writing production code.** Validate with a manual prototype (Zapier + Google Sheets + Loom demo).

5. **Budget 40% of revenue for maintenance** from day
