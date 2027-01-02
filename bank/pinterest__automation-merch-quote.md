# Automation merch quote

# How I Automated Merch Quote Generation and Cut My Pricing Errors to Near Zero

I used to spend forty minutes per order calculating costs across three different suppliers, then manually building quotes in a spreadsheet that inevitably had a formula error somewhere. Last year I built a small automation that handles the entire flow — from design specs to final customer quote — in under ninety seconds. Here's exactly how it works.

## The Problem I Was Solving

My print-on-demand workflow involved:
- Checking base costs across Printful, Printify, and Gooten for each product variant
- Adding my markup tier (15% for volume under 50, 22% for 50-200, 28% for 200+)
- Factoring in platform fees (Etsy 6.5%, Shopify 2.9% + $0.30, Amazon 15% referral)
- Building a clean PDF quote for the customer
- Logging everything in Airtable for tax time

One wrong cell reference in row 247 cost me $340 on a single hoodie order. That was the breaking point.

## The Stack I Built

**Core tools:**
- **n8n** (self-hosted on a $6/month DigitalOcean droplet) — workflow orchestration
- **Airtable** — product database, quote logs, customer records
- **Google Sheets** — supplier price matrices (updated monthly via CSV import)
- **PDFMonkey** — quote template rendering ($15/month for 500 docs)
- **SendGrid** — email delivery (free tier covers my volume)

**Why not Zapier or Make?** n8n's self-hosted model means zero per-execution fees. At 200+ quotes/month, that saves me ~$180/month versus Make's standard plan. The trade-off: I maintain the server. One Saturday last quarter the droplet ran out of disk space because log rotation failed. Thirty minutes of panic, fixed with a cron job. That's the honest cost.

## The Workflow Step by Step

### 1. Trigger: New Quote Request
A Typeform captures: product type, variant count, design complexity (simple/text/complex), quantity tiers, customer email. Webhook hits n8n.

### 2. Supplier Price Lookup
n8n queries the Google Sheets price matrix via the Sheets API. Each supplier has a tab with columns: `product_sku | variant | base_cost | volume_breaks_json`. Example row:
```
GILDAN_18500 | Black / L | 8.42 | {"1":8.42,"50":7.95,"200":7.40}
```
A Function node parses the JSON, finds the right volume tier, returns the lowest base cost across all three suppliers plus the supplier name.

### 3. Markup & Fee Calculation
Another Function node runs the math:
```javascript
const markup = qty >= 200 ? 1.28 : qty >= 50 ? 1.22 : 1.15;
const platformFee = platform === 'etsy' ? 0.065 : platform === 'shopify' ? 0.029 : 0.15;
const fixedFee = platform === 'shopify' ? 0.30 : 0;
const subtotal = baseCost * markup * qty;
const total = subtotal * (1 + platformFee) + fixedFee;
```
Returns: `baseCost`, `supplier`, `markupPct`, `platformFee`, `subtotal`, `total`, `perUnit`.

### 4. Quote Document Generation
PDFMonkey template uses Handlebars. Key fields:
- `{{quoteNumber}}` — auto-increment from Airtable
- `{{customerName}}` — from Typeform
- `{{lineItems}}` — array loop with variant, qty, unitPrice, lineTotal
- `{{subtotal}}`, `{{tax}}`, `{{total}}`
- `{{validUntil}}` — 14 days from generation (calculated in n8n, no hardcoded dates)

Template lives in PDFMonkey dashboard. n8n POSTs JSON, gets back a signed PDF URL valid for 7 days.

### 5. Log & Deliver
Airtable `Quotes` table gets a new record with all calculated fields plus the PDF URL. SendGrid emails the customer with the PDF attached and a "Approve & Pay" link to my Stripe payment page (separate automation).

### 6. Supplier Order Push (Optional)
If the customer approves, a second workflow triggers: pushes the order to the winning supplier's API (Printful/Printify/Gooten), updates Airtable status to "In Production," sends tracking to customer when available.

## Numbers That Matter

- **Build time:** 6 hours over two weekends (including learning n8n expressions)
- **Monthly cost:** $21 (droplet + PDFMonkey) vs $200+ on Make/Zapier
- **Quote generation time:** 40 min → 85 seconds median
- **Pricing errors:** 3-4/month → 0 in 8 months (the one near-miss was a supplier API change caught by my validation node)
- **Quote-to-order conversion:** 34% → 41% (faster turnaround = more closes)

## The Validation Layer That Caught the API Change

Between the price lookup and markup calculation, I added a Function node that flags anomalies:
```javascript
if (baseCost > previousAvg * 1.5 || baseCost < previousAvg * 0.5) {
  throw new Error(`Price anomaly for ${sku}: $${baseCost} vs avg $${previousAvg}`);
}
```
`previousAvg` comes from a rolling 30-day average stored in Airtable. When Printful restructured their hoodie pricing last spring, this node threw an error, the workflow stopped, and I got a Slack alert. Fixed the sheet in five minutes. Zero bad quotes sent.

## One Honest Limitation

**Complex multi-location shipping quotes still require manual review.** If a customer wants 50 shirts shipped to three addresses with different deadlines, the automation can't reliably calculate split shipping across suppliers. I flag these in Airtable with a "Manual Shipping" tag and handle them personally — about 2-3 per month. Could I automate it? Probably.
