# Automation side hustles

# How I Built Three Automation Side Hustles That Actually Pay the Bills

I started automating things because I hated doing the same task twice. Three years later, three different automation streams cover my mortgage. None of them are passive — they all need maintenance — but they're all built on skills I already had as a developer.

Here's what actually worked, what didn't, and the numbers behind each one.

## Hustle 1: Shopify Store Automations for Merchants

**What it is:** Custom apps and scripts that handle inventory sync, order routing, and customer segmentation for small Shopify stores.

**How I got the first client:** I posted in a niche Facebook group for print-on-demand sellers. Someone complained about manually copying orders from Shopify to their fulfillment spreadsheet every morning. I built a 200-line Node script that pulled orders via the Admin API, formatted them for their fulfillment partner's CSV spec, and emailed the file at 6 AM. Charged $300 setup + $150/month for hosting and monitoring.

**Current state:** 12 clients. Average $400/month each. Total: ~$4,800/month.

**Tech stack:** Node.js, Shopify Admin API (REST and GraphQL), PostgreSQL for logging, hosted on a $20/month DigitalOcean droplet with PM2.

**The hard part:** Shopify's API rate limits. The 2023-01 version changed how `X-Shopify-Shop-Api-Call-Limit` headers work. I spent a weekend rewriting the queue system to use leaky-bucket throttling. Now each client gets their own worker process so one store's burst doesn't stall the others.

**Revenue breakdown per client:**
- Setup: $300–$800 (one-time)
- Monthly retainer: $150–$500 depending on order volume
- Emergency fixes: $100/hour, maybe 2–3 hours/quarter per client

**Time investment now:** 4–6 hours/week. Mostly monitoring logs, handling API version upgrades twice a year, and onboarding new clients.

---

## Hustle 2: Lead Gen Scraping for Local Service Businesses

**What it is:** Automated lead collection from public sources (Google Maps, Yelp, Angie's List, county permit databases) delivered as cleaned CSV/Google Sheets to roofers, HVAC companies, and solar installers.

**How I got the first client:** Cold emailed 50 roofing companies in my metro area. Subject line: "I found 200 homeowners who pulled roof permits last month — want the list?" Three replied. One paid $500 for a test run. Closed a $1,200/month retainer after the first delivery converted 3 jobs.

**Current state:** 7 clients. $1,200–$2,500/month each. Total: ~$14,000/month.

**Tech stack:** Python (Playwright for JS-heavy sites, requests+lxml for static), Redis for deduplication, Postgres for storage, Apache Airflow for scheduling. Deployed on a $40/month Hetzner dedicated server (needed the CPU for parallel browser contexts).

**The hard part:** Site structure changes. Yelp redesigned their search results page last quarter and broke 3 of my 12 scrapers. I now budget 10% of revenue for "selector maintenance" — a quarterly sprint where I verify every selector against live pages and update the Page Object classes.

**Legal/ethical guardrails I actually follow:**
- Only public data, no login walls
- Respect `robots.txt` and `Crawl-delay`
- One request per 2–3 seconds per domain
- No personal data beyond business name, phone, address
- Clients sign a data-use addendum

**Revenue breakdown per client:**
- Setup: $1,000–$2,500 (scraper development + first delivery)
- Monthly: $1,200–$2,500 (weekly deliveries + schema updates)
- Ad-hoc: $200 per custom source addition

**Time investment now:** 8–10 hours/week. Scraper maintenance is the bulk. New client onboarding takes ~20 hours over two weeks.

---

## Hustle 3: Notion → PDF Report Generator for Agencies

**What it is:** Agencies store client reporting data in Notion databases. My tool pulls the data, applies a branded template, generates a PDF, and emails it to the client on a schedule.

**How I got the first client:** I was *that* agency's contractor. Their account manager spent 3 hours every Friday copying numbers from Notion into InDesign. I built a proof-of-concept in a weekend using Notion's API and `pdfmake`. They paid $2,000 for the v1 and $400/month after.

**Current state:** 5 agency clients. $400–$900/month each. Total: ~$3,200/month.

**Tech stack:** TypeScript, Notion SDK, `pdfmake` for PDF generation (chose over Puppeteer for speed — 200ms vs 3s per report), SendGrid for email, hosted on Vercel Pro ($20/month).

**The hard part:** Notion's API doesn't support webhooks. I poll every 15 minutes using a cron job. The 3 requests/second limit means I stagger clients across different minute offsets. Also, rich text parsing is a nightmare — Notion returns nested block trees. I wrote a recursive transformer that handles 90% of cases; the other 10% I fix manually when clients complain.

**Revenue breakdown per client:**
- Setup: $1,500–$3,000 (template building + Notion schema mapping)
- Monthly: $400–$900 (generation + delivery + template tweaks)
- Template revisions: $150/hour after first 2 hours/month included

**Time investment now:** 2–3 hours/week. Mostly template adjustments when clients rebrand.

---

## The Honest Limitation Nobody Talks About

**Client concentration risk.** My top 3 clients across all three hustles represent 42% of total revenue. If one roofing company switches to a cheaper offshore scraper, or one agency hires an internal ops person, I lose $2,500–$3,000/month overnight.

I've tried to mitigate this by:
- Contract minimums (3-month notice for cancellation)
- Diversifying across industries (roofing ≠ HVAC ≠ solar)
- Building "switching cost" into the product (custom templates, proprietary deduplication logic)

But the risk is real. I keep 6 months of expenses in a separate account
