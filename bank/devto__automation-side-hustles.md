# Automation side hustles

# How I Built Three Automation Side Hustles That Actually Pay the Bills

I've been building automation tools for clients since 2019. Most of what I see sold as "passive income automation" is either snake oil or requires way more maintenance than advertised. Here's what actually worked for me, the numbers behind each, and where I still lose time.

## The Three That Stuck

### 1. Invoice Processing for Creative Agencies

**What it does:** Watches a shared Google Drive folder, extracts line items from PDF invoices using OCR, validates against a rate card in Airtable, and pushes approved entries to QuickBooks via API.

**Stack:** Python (pdfplumber, pytesseract), Google Drive API, Airtable API, QuickBooks Online API, hosted on Railway ($5/month).

**Revenue:** $2,800/month from 4 agencies on monthly retainer ($700 each).

**Time to build:** 3 weeks of evenings. First paying client at week 4.

**Maintenance:** ~3 hours/month. Mostly handling edge cases—handwritten notes on scanned receipts, vendors who change invoice formats without notice, QuickBooks API rate limits during tax season.

**The catch:** I underestimated how often agencies switch accounting software. One client migrated to Xero mid-contract. Rebuilding the integration took 40 hours. Now I charge a $500 "platform migration fee" upfront.

---

### 2. E-commerce Listing Syndication

**What it does:** Takes a master product CSV from a supplier, transforms it for Shopify, Amazon, Etsy, and eBay simultaneously—handling each platform's required fields, image specs, and category mappings.

**Stack:** Node.js, Supabase (PostgreSQL + cron), Shopify Admin API, Amazon SP-API, Etsy API, eBay Browse API. Hosted on Fly.io ($12/month).

**Revenue:** $4,200/month from 6 sellers. Pricing: $500 setup + $200/month per store.

**Time to build:** 6 weeks. Amazon SP-API approval alone took 3 weeks.

**Maintenance:** ~8 hours/month. Amazon changes their flat-file templates quarterly. Etsy's API has undocumented rate limits that trigger 429s during holiday rushes. I built a retry queue with exponential backoff after losing 200 listings one Black Friday.

**The catch:** Amazon SP-API is a nightmare. Their developer support is nonexistent. I spend 60% of maintenance time just on Amazon issues. If I started over, I'd skip Amazon and focus on the other three—they're 80% of revenue for 20% of the headaches.

---

### 3. Lead Enrichment for B2B Sales Teams

**What it does:** Takes a domain list from a Google Sheet, enriches each company with employee count, tech stack, funding history, and decision-maker emails via Apollo and Clearbit APIs, then scores leads against the client's ICP criteria.

**Stack:** TypeScript, n8n (self-hosted on Hetzner VPS, €4.50/month), Apollo API, Clearbit API, Google Sheets API.

**Revenue:** $1,900/month from 3 clients on usage-based pricing ($0.15/enriched lead, $300/month minimum).

**Time to build:** 2 weeks. n8n cut development time in half versus custom code.

**Maintenance:** ~2 hours/month. API credits run out, webhook URLs change, clients add columns to the input sheet without telling me.

**The catch:** Data quality varies wildly. Apollo's email verification is ~70% accurate for companies under 50 employees. I built a "confidence score" column so clients know which leads to trust, but I still get complaints when they bounce. I eat the cost of bad data—about $40/month in API credits on unverifiable leads.

---

## What I'd Tell My Past Self

**Charge for onboarding.** Every client needs custom field mappings, test runs, and handoff documentation. My first two clients got 20 hours of "free" setup. Now I charge $1,500–$3,000 upfront depending on complexity.

**Build observability first.** Every automation gets a health dashboard: last successful run, error rate, queue depth, API quota remaining. I use Grafana + Loki on the same Hetzner VPS. Clients can see it; I get alerted on Telegram when something breaks. This alone cut emergency calls by 90%.

**Say no to "quick" custom requests.** A client once asked to "just add one more field" to the Amazon feed. That field required a parent-child variation restructure. 30 hours later, I learned to scope change requests formally with time estimates.

**Document the failure modes.** Each system has a `RUNBOOK.md` with: common errors, how to replay failed jobs, API credential rotation steps, and my emergency contact. When I got COVID and was offline for a week, two clients kept running because they followed the runbook.

---

## The Honest Trade-off

**You are the reliability layer.** These aren't "set and forget." When an API deprecates, a client changes their process, or a platform bans an IP range, you fix it. The money is good—$8,900/month across three hustles—but it's not passive. It's a part-time job with better hourly rates and no meetings.

I spend 15–20 hours/month maintaining all three. That's ~$45/hour effective rate after infrastructure costs. Not life-changing, but it paid off my student loans in 18 months and funds my index fund contributions automatically.

If you want true passive income, buy dividend stocks. If you want to build systems that solve painful problems and get paid well for the operational burden, automation side hustles deliver. Just know what you're signing up for.
