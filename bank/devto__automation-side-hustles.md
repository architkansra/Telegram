# Automation side hustles

# How I Built Three Automation Side Hustles That Pay My Mortgage

---

I didn't set out to build a portfolio of automated income streams. I was a senior backend engineer at a fintech company, burning out on 60-hour weeks, and I needed something that didn't require trading more hours for dollars.

Three years later, three systems run with about four hours of maintenance per month combined. They cover my mortgage, car payment, and most groceries. Here's exactly how each one works, what it cost to build, and where they still break.

---

## Hustle 1: PDF Invoice Parser for Freelance Agencies

**Monthly revenue:** $2,100  
**Build time:** 6 weekends  
**Stack:** Python, FastAPI, PostgreSQL, hosted on Railway ($20/month)  
**Maintenance:** 30 minutes/month

### The problem
Creative agencies get 50–200 PDF invoices monthly from contractors. Someone manually keys line items into QuickBooks. At $35/hour for a bookkeeper, that's $1,500–3,000/month in labor.

### The solution
A webhook endpoint that accepts forwarded emails, extracts PDFs, runs them through `pdfplumber` + regex for line items, validates against a contractor database, and pushes structured JSON to QuickBooks via their API.

### The numbers
- 12 agency clients at $175/month each
- $20/month hosting, $15/month QuickBooks API sandbox
- 98.7% extraction accuracy on first pass; the rest flag for human review
- Churn: 1 client in 18 months (agency folded)

### The hard part
QuickBooks OAuth tokens expire every 180 days. I built a rotating token manager with email alerts, but two clients still missed the renewal window and lost three days of sync. Now I run a cron that checks token health daily and auto-refreshes at 150 days.

---

## Hustle 2: Etsy Listing Optimizer for Print-on-Demand Sellers

**Monthly revenue:** $1,400  
**Build time:** 4 weekends + 2 weeks of iteration  
**Stack:** Node.js, Puppeteer, Redis, hosted on Fly.io ($35/month)  
**Maintenance:** 45 minutes/month

### The problem
Print-on-demand sellers upload 50–500 designs but write terrible titles/tags. They copy competitors or stuff keywords randomly. Conversion suffers.

### The solution
A browser extension that scrapes the seller's own shop + top 20 competitors for a given design, analyzes title/tag patterns via frequency analysis, and generates optimized metadata. Seller clicks "Apply," extension fills Etsy's edit form via DOM injection.

### The numbers
- 89 active subscribers at $19/month (grandfathered 34 at $12)
- $35/month hosting, $8/month Redis
- Average subscriber lifts conversion 12–18% in first 60 days (self-reported)
- Support load: ~3 tickets/week, mostly "how do I install the extension"

### The hard part
Etsy changes their DOM structure quarterly. Two major breakages in 18 months cost me a weekend each to fix. I now maintain a visual regression test suite (Playwright, 47 tests) that runs nightly and alerts me via Discord webhook when selectors shift.

---

## Hustle 3: Shopify Abandoned Cart Recovery via SMS

**Monthly revenue:** $3,200  
**Build time:** 8 weekends  
**Stack:** Go, Twilio, Shopify Admin API, hosted on Render ($45/month)  
**Maintenance:** 20 minutes/month

### The problem
Shopify's built-in email recovery averages 3–5% conversion. SMS gets 18–22% but Shopify charges $0.015/SMS + $0.0075/segment on top of Twilio rates. Merchants pay double.

### The solution
A private Shopify app that watches `checkouts/update` webhooks, waits 45 minutes, checks if order exists, then sends a personalized SMS via Twilio with a dynamic discount code (generated via Price Rule API). Merchant configures template, delay, discount % in a simple admin dashboard.

### The numbers
- 23 stores at $149/month (tiered: $99 for <500 orders/mo, $299 for >2,000)
- $45/month hosting, ~$180/month Twilio across all stores
- Average recovery rate: 19.3% of abandoned carts
- One store does $47k/month recovered; smallest does $1.2k

### The hard part
Twilio carrier filtering. Three stores had messages blocked for "spam-like content" because their templates used "FREE" and "URGENT." I built a template validator that scores against known trigger words, but merchants still write bad copy. Now I require template approval before going live—adds friction, cuts support tickets 80%.

---

## The Shared Infrastructure I Wish I'd Built First

All three hustles now share:

| Component | Tool | Cost |
|-----------|------|------|
| Error tracking | Sentry (free tier) | $0 |
| Uptime monitoring | UptimeRobot (free) | $0 |
| Log aggregation | Loki + Grafana Cloud (free) | $0 |
| Deployments | GitHub Actions → Docker → Fly/Render/Railway | $0 |
| Billing | Stripe Billing Portal | 0.8% + $0.30 |
| Customer auth | Clerk (free up to 10k MAU) | $0 |

Total shared overhead: **$0/month**.

I didn't set this up until Hustle 2. Before that, each had its own half-baked logging, custom Stripe webhook handlers, manual deploy scripts. The refactor took a weekend and saved me ~6 hours/month of "why is this down" debugging.

---

## The Honest Trade-off

**You don't own the platform risk.**

Hustle 2 lives on Etsy's DOM. Hustle 3 lives on Shopify's webhook reliability and Twilio's carrier policies. Hustle 1 lives on QuickBooks' API stability. Any of them can break my revenue overnight with a policy change, API deprecation, or price hike.

I mitigate this three ways:
1. **Diversification** — no single hustle >50% of total revenue
2. **Data port
