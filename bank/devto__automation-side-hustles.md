# Automation side hustles

# How I Built Three Automation Side Hustles That Actually Pay the Bills

I've been automating things for other people since 2019. Not the "passive income" fantasy you see on YouTube—real, boring, recurring revenue from scripts that handle tedious work businesses hate doing manually.

Here's what actually works, what doesn't, and the numbers behind each.

---

## The Three That Stuck

### 1. Shopify Order → Google Sheets → Email Digest

**The problem:** A client running a mid-sized Shopify store (200–400 orders/day) needed daily sales summaries for their warehouse team and accountant. They were manually exporting CSVs every morning at 6 AM.

**The build:** A Node.js script running on a $5 DigitalOcean droplet, triggered by cron at 5:30 AM. Uses the Shopify Admin API (REST, not GraphQL—simpler for this use case), pulls orders with `financial_status:paid` and `fulfillment_status:unfulfilled`, writes to a Google Sheet via the Sheets API v4, then sends a formatted email via SendGrid.

**Time to first dollar:** 3 weeks (2 weeks building, 1 week testing with their data)

**Monthly revenue:** $380/month (retainer for maintenance + $50/month for "priority fixes")

**Stack:** Node 18, `shopify-api-node`, `googleapis`, `sendgrid`, PM2 for process management

**The catch:** Shopify API rate limits (2 calls/second on REST) mean the script takes 12–15 minutes for 400 orders. I built in exponential backoff and a checkpoint system so it resumes if the droplet restarts mid-run. Still, if they hit a flash sale (800+ orders), the digest arrives late. I charge extra for a dedicated worker queue—but they haven't upgraded yet.

---

### 2. Real Estate Lead Scraper → Airtable CRM

**The problem:** A property investor buying off-market deals needed leads from county tax delinquency lists, probate filings, and eviction records. Three different county websites, zero APIs, all behind Cloudflare.

**The build:** Python + Playwright (headless Chromium) running on a Railway hobby plan ($5/month). Three separate scrapers, each handling:
- Pagination quirks (one site uses POST with hidden form tokens, another uses infinite scroll)
- CAPTCHA challenges (2Captcha integration, $0.002/solve)
- Data normalization into a shared schema: `owner_name`, `property_address`, `mailing_address`, `phone`, `email`, `source`, `scraped_at`

**Time to first dollar:** 6 weeks (scrapers are fragile; county sites change markup quarterly)

**Monthly revenue:** $650/month (base) + $150–$400/month in "site broke, fix it now" fees

**Stack:** Python 3.11, Playwright, `airtable-python-wrapper`, 2Captcha, Railway

**The catch:** Maintenance is the real cost. Every 3–4 months, one county redesigns their site and the scraper breaks. I spend 2–6 hours fixing it, usually on a weekend. The client knows this and pays the emergency rate. If I got hit by a bus, they'd be screwed—I've documented the selectors and flow, but Playwright scripts need a human to debug DOM changes. That's the single point of failure.

---

### 3. Invoice PDF → QuickBooks Online Line Items

**The problem:** A landscaping company receives 50–80 vendor invoices/month as PDFs. Their bookkeeper was manually typing line items into QBO.

**The build:** A two-step pipeline:
1. **Extraction:** AWS Textract (async API) pulls tables from PDFs. I wrote a post-processor that handles Textract's tendency to split merged cells and misread handwritten numbers.
2. **Import:** QuickBooks Online API v3 creates `Bill` objects with line items. Idempotency key = `vendor_name + invoice_number + total_amount` prevents duplicates on re-runs.

**Time to first dollar:** 4 weeks (Textract tuning took longer than the QBO integration)

**Monthly revenue:** $420/month flat retainer

**Stack:** Python, `boto3`, `quickbooks-python`, Redis (for idempotency keys), hosted on Fly.io ($3/month)

**The catch:** Textract accuracy on handwritten fields hovers at 87%. The bookkeeper still reviews every bill before syncing. I built a "confidence score" dashboard so they only spot-check low-confidence extractions, but it's not hands-off. They save ~10 hours/month, not the 20 they hoped for.

---

## What I'd Tell My Past Self

**Charge for monitoring, not just code.** Every client asks "what if it breaks?" Build observability in from day one: structured logs (I use `pino` + Loki/Grafana free tier), alerting on failure (PagerDuty free tier → SMS), and a health endpoint the client can bookmark. I charge $50–$100/month for this. It pays for the infrastructure and buys me sleep.

**Spec the escape hatch.** Every contract includes: "Client receives all source code, infrastructure-as-code (Terraform), and a 30-minute walkthrough. If I disappear, you can deploy this yourself or hire someone else." Two clients have taken me up on the walkthrough. Zero have fired me.

**Say no to "just add this one field."** Scope creep kills automation margins. I quote a fixed price for the agreed spec. Changes = new quote, minimum 2-hour block. One client tried to negotiate this away—I walked. They came back three weeks later.

**The platform risk is real.** Two of these three hustles depend on APIs I don't control (Shopify, QuickBooks, Airtable). If any of them deprecate an endpoint or change pricing, I have to rebuild. I keep 20% of revenue in a "rebuild fund" and review API changelogs monthly.

---

## The Honest Limitation

**This doesn't scale past ~$3k/month without hiring.**

Each hustle caps at 1–2 clients because:
- Custom scrapers can't be productized (every county site is different)
- API integrations need per-client credential management and data isolation
- Maintenance burden grows linearly with clients

I've tried templating. Built a "Shopify → Sheets" boilerplate. Still takes 8–12 hours to customize per store (webhook config, field mapping, email template, testing). At my rate, that's $1,200–$1,800 setup—too high for most small merchants, too low for agencies.

The only way past this ceiling is either:
1. **Product
