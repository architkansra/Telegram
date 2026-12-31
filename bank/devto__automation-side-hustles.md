# Automation side hustles

# How I Built Three Automation Side Hustles That Pay My Mortgage

I didn't set out to build automation side hustles. I set out to stop doing the same stupid tasks over and over at my day job.

Six years ago I was a mid-level backend engineer at a logistics company. My team processed 400+ carrier invoices monthly. Each one arrived as a PDF with different formatting. Someone—usually me—manually keyed data into our TMS. Eight hours every month. Mind-numbing work that a script could handle in minutes.

That was the first one.

## Hustle 1: Invoice Extraction Service

**The problem:** Small freight brokers (5–50 trucks) get buried in carrier invoices. They can't afford enterprise TMS modules. They use spreadsheets.

**The solution:** A Python service that watches an email inbox, extracts structured data from PDF attachments using pdfplumber + regex fallbacks, validates against a carrier master list, and outputs a clean CSV ready for QuickBooks import.

**Stack:** FastAPI, PostgreSQL, Celery/Redis for queueing, hosted on a $20/month DigitalOcean droplet. PDF parsing with pdfplumber (handles 85% of layouts), Tesseract OCR fallback for scanned docs.

**Revenue model:** $0.75 per invoice processed. Monthly billing via Stripe. Average client processes 120 invoices/month = $90 MRR per client.

**Current state:** 47 active clients. $4,230 MRR. Two hours maintenance per month—mostly adding new carrier templates when someone switches formats.

**The hard part nobody mentions:** Carrier invoice formats change without notice. I maintain a template library of 230+ carriers. When a major carrier redesigns their invoice, three clients email me at 6 AM. I've automated the *extraction*, not the *maintenance*.

---

## Hustle 2: Shopify Order Sync for Etsy Sellers

**The problem:** Makers sell on Etsy *and* Shopify. Inventory gets out of sync. They oversell. Customers get angry. They manually update both platforms every evening.

**The solution:** A middleware service using Shopify's Admin API and Etsy's v3 API. Webhooks on both sides trigger inventory reconciliation every 15 minutes. Handles variants, bundles, and "personalization" fields that Etsy supports but Shopify doesn't natively.

**Stack:** Node.js/TypeScript, hosted on Railway ($5/month hobby plan, scales to $20). PostgreSQL for state. BullMQ for job queue. Shopify App Bridge for the embedded admin UI.

**Revenue model:** $29/month flat per connected store pair. 68 paying stores = $1,972 MRR.

**The trap:** Etsy's API rate limits are brutal—10 requests/second per app, shared across *all* users. I built a token-bucket rate limiter with priority queues (orders > inventory > listings). Still hit limits during Black Friday. Added a "burst mode" that queues excess and processes overnight. Customers accepted it once I explained why.

**Maintenance reality:** Shopify API versions deprecate yearly. Etsy changes OAuth scopes without announcement. I budget 4–6 hours quarterly for API migrations.

---

## Hustle 3: Lead Enrichment for Cold Email Agencies

**The problem:** Agencies send 5,000+ cold emails/week. They buy lead lists with name + company + title. No email, no phone, no LinkedIn. Bounce rates kill deliverability.

**The solution:** An enrichment pipeline that takes a CSV, runs each row through:
1. Hunter.io API (email discovery)
2. Dropcontact (email verification + LinkedIn URL)
3. Apollo.io (phone + technographics)
4. Custom deduplication + confidence scoring

Outputs an enriched CSV with bounce-risk flags. Agencies upload, download, pay per row.

**Stack:** Python (pandas for CSV handling), FastAPI, Celery workers on AWS Spot instances (90% cost savings vs on-demand). PostgreSQL for job tracking. Stripe metered billing.

**Revenue model:** $0.08 per enriched row. Minimum $15/job. Average job: 3,200 rows = $256. 12–15 jobs/week = $3,800 MRR.

**The limitation I'm honest about:** Data quality varies wildly by industry. SaaS companies: 78% email find rate. Construction contractors: 34%. I built a "preview" endpoint that samples 50 rows free so clients know what they're buying. Reduced refund requests from 12% to under 2%.

---

## What These Have in Common

| Factor | Invoice Extraction | Shopify/Etsy Sync | Lead Enrichment |
|--------|-------------------|-------------------|-----------------|
| **Initial build time** | 3 weeks | 5 weeks | 2 weeks |
| **First paying customer** | Week 4 | Week 7 | Week 3 |
| **Monthly maintenance** | 2 hrs | 4 hrs | 6 hrs |
| **Churn rate (annual)** | 8% | 14% | 22% |
| **Biggest risk** | Carrier format changes | API deprecations | Data provider pricing |

**Pattern I didn't expect:** The highest-churn product (lead enrichment) has the highest ARPU. The lowest-churn (invoice extraction) has the lowest ARPU. I'm testing a hybrid pricing model on the enrichment side—$49/month base + $0.04/row—to stabilize revenue.

---

## Tools I Actually Use (Not Affiliate Links)

- **Monitoring:** Uptime Kuma (self-hosted) + PagerDuty free tier for SMS alerts
- **Logging:** Loki + Grafana on the same $20 droplet
- **Deployments:** GitHub Actions → Docker → Docker Compose on VPS. Zero-downtime deploys with `docker compose up -d --no-deps --build api`
- **Database backups:** `pg_dump` to Backblaze B2 via cron. $0.80/month for all three apps.
- **Email transactional:** Postmark (reliability > price). $10/month covers everything.
- **Customer support:** Plain Gmail + labels. No helpdesk SaaS. 47 clients = ~3 emails/week.

---

## The Trade-Off Nobody Talks About

**You become the on-call engineer for other people's businesses.**

When a client's Shopify webhook stops firing at 11 PM Saturday, they text me. When Hunter.io changes their response format and my enrichment pipeline silently
