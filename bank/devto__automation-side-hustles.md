# Automation side hustles

# Building Automation Side Hustles That Actually Pay the Bills

I've built three automation side projects that collectively generate $2,400–$3,100 monthly. None required venture funding, none went viral, and two of them started as scripts I wrote to avoid doing repetitive work at my day job.

Here's what actually works, what wastes time, and the numbers behind each.

---

## The Three Projects

### 1. E-commerce Listing Sync ($1,200–$1,600/mo)

A Python service that keeps inventory, pricing, and descriptions synchronized across Shopify, Etsy, and Amazon for 12 small sellers. Each pays $99–$149/month.

**Stack:** FastAPI, PostgreSQL, Celery/Redis, hosted on a $40/mo DigitalOcean droplet. Webhooks from each platform trigger updates; a nightly cron reconciles drift.

**The hard part:** Platform API rate limits. Etsy allows 100 requests/second but bursts get you banned. Amazon SP-API requires a security review that took 6 weeks. Shopify's webhook retry logic is documented poorly—I lost 3 days debugging why inventory wasn't decrementing on refunds.

**Maintenance:** ~3 hours/month. Mostly handling API version deprecations and one seller who manually edits listings on Etsy then wonders why they revert.

### 2. Invoice Data Extraction for Agencies ($700–$900/mo)

Six marketing agencies upload PDF invoices to a shared Google Drive folder. A Cloud Function extracts line items, categorizes by client/project, and appends to a master Google Sheet they use for utilization reporting.

**Stack:** Google Cloud Functions (Python), Document AI for OCR, Google Sheets API. $12/mo in Cloud costs.

**The hard part:** Document AI struggles with handwritten notes and tables spanning pages. I built a fallback that flags low-confidence extractions and emails the agency admin. About 8% of invoices need manual review.

**Maintenance:** ~1 hour/month. Agencies change invoice formats quarterly; I update the parsing rules when they complain.

### 3. Appointment No-Show Recovery ($500–$600/mo)

Three dental practices and one med-spa. When a patient no-shows, the practice management system (Dentrix, Eaglesoft, or a custom one) triggers a webhook. My service waits 15 minutes, then sends an automated SMS with a one-click reschedule link. 23% conversion rate.

**Stack:** Node.js on Railway ($20/mo), Twilio for SMS ($0.0075/message), SQLite for state. HIPAA-compliant because I don't store PHI—just appointment IDs and phone numbers.

**The hard part:** Each PMS has different webhook payloads. One sends patient name in `patient.firstName`, another in `pt_name`. I maintain a normalization layer per integration. Also: carrier filtering blocks ~12% of SMS. I added email fallback for those.

**Maintenance:** ~2 hours/month. Mostly adding new practices and tweaking message timing.

---

## How I Found These

I didn't browse "side hustle ideas" lists. I looked at:

1. **My own day job pain** — The listing sync started because I managed a friend's Shopify store and hated copying prices to Etsy manually.
2. **Friends' complaints** — The invoice extractor came from a beer conversation with an agency owner who spent 6 hours monthly copying PDF data.
3. **Adjacent industries** — The no-show recovery came from my dentist mentioning their front desk calls no-shows manually.

**Pattern:** Every project solves a *specific, recurring, measurable* problem for a *specific type of business* that already spends money on software.

---

## The Acquisition Playbook

| Channel | Customers Acquired | Cost | Time to First Paying Customer |
|---------|-------------------|------|-------------------------------|
| Direct outreach to warm contacts | 8 | $0 | 2–4 weeks |
| Cold email (50/week, highly targeted) | 4 | $120 (Apollo + Lemlist) | 6–10 weeks |
| Referral from existing customers | 6 | $0 | 3–8 weeks |
| Upwork/agency marketplaces | 0 | $200 in connects | N/A |

**Cold email that worked:** Subject: "Etsy/Shopify inventory drift" — 2 sentences referencing their specific store, 1 sentence about the problem, 1 sentence about my solution, 1 question. 34% reply rate. No templates, no "quick call?" asks.

**What failed:** Posting in Facebook groups, Reddit, Product Hunt, launching on AppSumo. Zero paying customers from any.

---

## Pricing Model That Stuck

Monthly subscription, no contracts, cancel anytime. Three tiers per product based on volume (SKUs, invoices, appointments). Annual discount = 2 months free.

**Why not usage-based?** Predictable revenue lets me plan capacity. Customers prefer predictable bills. The one agency on usage-based pricing churned at month 4 because their volume spiked and they felt nickel-and-dimed.

**Why not lifetime deals?** I need ongoing revenue to justify maintenance. Lifetime customers become support burdens without revenue.

---

## The Honest Trade-Offs

**You are on call.** When Shopify's API goes down at 2 AM, your customers' syncs fail. They email you. I've been woken up 4 times in 18 months. I added PagerDuty ($25/mo) and a status page, but the buck stops with you.

**Platform risk is real.** Etsy could change their API terms tomorrow. One policy change could kill 40% of my listing sync revenue. I mitigate by keeping costs low (single droplet, no employees) and maintaining 6 months of runway.

**Growth hits a ceiling.** At ~$3k MRR, you're doing all the sales, support, and engineering. Hiring a contractor for support costs $1,500/mo and introduces quality risk. I've chosen to stay small rather than manage people.

**Taxes are annoying.** Four 1099s, quarterly estimated payments, home office deduction calculations. Budget 5–8 hours/quarter or hire a CPA ($300/quarter).

---

## What I'd Do Differently

1. **Charge more from day one.** First listing sync customer paid $49/mo. Same feature set now costs $129. Grandfathering early customers creates a two-tier support burden.
2. **Build admin tooling earlier.** I spent 6 months manually running SQL to debug customer issues. A simple internal dashboard (Retool, $100/mo) would have paid for itself in week 2.
3. **Document the "why" not just the "how."** My code has comments. My architecture decisions live in my head. When I revisit the invoice parser after 8 months, I waste hours reconstructing context.

---

## Starter
