# Automation side hustles

# How I Built Three Automation Side Hustles That Pay My Mortgage

I didn't set out to build a portfolio of automation income streams. I started with a single Python script that saved me four hours a week at my day job, and a coworker offered me $200 to customize it for their team. That was the proof of concept I needed.

Five years later, three distinct automation products cover my mortgage payment every month. Here's exactly how each one works, what they earn, and the trade-offs nobody talks about.

---

## Hustle 1: E-commerce Order Routing Bot

**Monthly revenue:** $1,800–$2,200  
**Time investment:** 3–4 hours/month maintenance  
**Tech stack:** Python, Shopify API, Google Sheets, Zapier

A friend runs a mid-sized Shopify store doing ~3,000 orders/month across three warehouses. Their team manually copied order data into a Google Sheet, filtered by SKU and destination, then emailed CSV files to each fulfillment center. Errors meant wrong items shipped, chargebacks, and angry customers.

I built a middleware service that:
1. Polls Shopify's REST Admin API every 15 minutes for new paid orders
2. Enriches each line item with warehouse assignment rules (stored in a separate Google Sheet they control)
3. Pushes formatted CSVs to each warehouse's SFTP drop folder
4. Tags orders in Shopify with fulfillment status and tracking links

**The numbers:** They pay $1,500/month base + $0.10/order over 2,000. Average month lands around $1,950. I spend roughly 90 minutes per quarter updating API versions or adjusting logic when they add a warehouse.

**The catch:** Shopify's rate limits are brutal during flash sales. Black Friday 2022 broke the poller—I had to implement exponential backoff and a dead-letter queue in one night while orders piled up. Now I maintain a separate "burst mode" that spins up a temporary worker on Railway ($5/month) when webhook volume exceeds 100/minute.

---

## Hustle 2: Real Estate Lead Enrichment Pipeline

**Monthly revenue:** $900–$1,300 (seasonal)  
**Time investment:** 2 hours/month  
**Tech stack:** Node.js, Puppeteer, Airtable, Twilio, SendGrid

A realtor friend complained that Zillow/Realtor.com leads arrived with just a name and phone number. Her team spent 20 minutes per lead manually searching county records, LinkedIn, and Facebook to qualify before calling.

The pipeline:
1. Webhook receives new lead from their CRM (Follow Up Boss)
2. Puppeteer scrapes county assessor sites for property ownership history, tax assessed value, and equity position
3. Clearbit enrichment adds employment, company size, LinkedIn URL
4. Twilio Lookup validates phone type (mobile vs landline) and carrier
5. Scored lead (0–100) lands in Airtable with "Call Now" / "Nurture" / "Trash" tags
6. Automated SMS + email sequence triggers for "Nurture" tier

**The numbers:** She pays $0.75/enriched lead, minimum $500/month. Volume swings wildly—January runs ~600 leads, July ~1,200. My costs: $45/month for Clearbit, $20 for Twilio, $5 for Railway hosting. Net margin ~85%.

**The catch:** County websites change HTML structure without notice. I maintain 47 separate scraper modules. When Cook County (Illinois) redesigned their portal last year, 3,200 leads errored out before I caught it. Now I run a daily "canary" test against each scraper and alert on schema changes—but I still lose ~2% of leads to silent failures.

---

## Hustle 3: SaaS Churn Prediction Micro-SaaS

**Monthly revenue:** $2,400 (flat, 12 customers at $200/mo)  
**Time investment:** 6–8 hours/month (support + feature requests)  
**Tech stack:** FastAPI, PostgreSQL, Redis, Stripe, React admin panel

This one started as an internal tool at my last full-time job. The CS team needed to know which accounts would churn 60 days before renewal. I built a lightweight ML pipeline using only behavioral signals—login frequency, feature adoption depth, support ticket sentiment, invoice payment timing.

When I left, I negotiated rights to the model (not the customer data) and rebuilt it as a standalone B2B product. Current version:
- Ingests event data via Segment/webhook/CSV upload
- Computes 47-day rolling features per account
- XGBoost model outputs churn probability + top 3 risk factors
- Daily sync pushes scores to Salesforce/HubSpot custom fields
- Admin panel lets CSMs set intervention thresholds and track save rates

**The numbers:** 12 customers at $200/month = $2,400 MRR. Churn on *my* product is 0% in 18 months (knock wood). Support load is low—mostly onboarding new event schemas. Biggest cost is my time selling: 3–4 demo calls/month to maintain pipeline.

**The catch:** Enterprise sales cycles are 60–90 days. I've had three "verbal yes" deals ghost after legal review. The model also degrades silently—feature drift means I must retrain quarterly and validate against holdout sets. One customer's score distribution shifted 15 points over six months because they launched a mobile app that changed login patterns. I caught it in a scheduled audit, but it's a reminder: *models rot.*

---

## The Honest Trade-Off Nobody Mentions

**You become the on-call engineer for other people's revenue.**

When the Shopify bot goes down, my friend loses $12K/hour in unfulfilled orders. When the lead pipeline breaks, the realtor's team wastes 40 hours on manual research. When the churn model drifts, a CSM might miss a saveable account worth $50K ARR.

I've taken calls at 11 PM, canceled weekend plans, and debugged production issues from a hotel lobby. The "passive income" narrative is a lie—these are *products with customers*, and customers have SLAs (explicit or implied).

I mitigate this three ways:
1. **Contractual boundaries:** Each agreement defines "business hours support" and "emergency rate" ($300/hr, 2-hour minimum). I've invoked emergency rate twice in five years.
2. **Observability first:** Every service has health endpoints, structured logs to Loki, and P
