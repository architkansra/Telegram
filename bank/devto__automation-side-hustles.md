# Automation side hustles

# How I Built Three Automation Side Hustles That Pay My Rent (And the One That Failed)

I didn't set out to build a portfolio of automation income streams. I just got tired of doing the same repetitive tasks for clients and started scripting my way out of them. Three years later, three of those scripts pay my rent. The fourth one cost me $2,300 and six months.

Here's the breakdown.

## The One That Failed: Instagram Growth Bot

**The idea:** Automate follow/unfollow, story viewing, and DM outreach for local businesses. Charge $297/month per account.

**What I built:** A Python + Selenium pipeline running on three DigitalOcean droplets. Proxy rotation via Bright Data. PostgreSQL for account state. A React dashboard for clients to monitor activity.

**The numbers:** 14 paying clients at peak. $4,158 MRR.

**Why it died:** Instagram's graph API changes in late 2022 broke the login flow. Then they introduced device fingerprinting that Selenium couldn't spoof reliably. I spent six weeks fighting CAPTCHAs and browser fingerprint detection. The maintenance burden exceeded revenue. I refunded everyone and shut it down.

**The lesson:** Building on someone else's platform without an official API is a ticking clock. I knew this going in. I did it anyway because the money was easy. That was the mistake.

---

## Hustle #1: Etsy Listing Generator for Print-on-Demand Sellers

**The problem:** POD sellers spend 20-40 minutes per listing: title optimization, 13 tags, description, mockup placement, pricing math.

**My solution:** A Node.js CLI tool that takes a design concept ("vintage mushroom foraging illustration") and outputs a complete, SEO-optimized listing JSON. It hits Etsy's API for category-specific attribute requirements, pulls keyword volume from Marmalead's public endpoints, and generates mockups via Printful's API.

**Tech stack:** TypeScript, Commander.js for CLI, Prisma + SQLite for local caching, BullMQ for queueing API calls to respect rate limits.

**Revenue model:** $47 one-time purchase + $12/month for API key access (covers my Marmalead/Printful costs). 312 lifetime customers. ~$1,800/month net after infrastructure (~$40/month on Railway).

**The workflow a customer actually runs:**
```bash
npx etsy-lister generate "minimalist line art cat" --style vintage --niche home-decor
# Outputs: listing.json ready for Etsy bulk upload CSV
```

**Honest limitation:** It only works for flat-print products (posters, t-shirts, mugs). 3D items like embroidery or all-over-print have too many placement variables. I turn away ~15% of inquiries because of this.

---

## Hustle #2: Invoice Reconciliation for Freelance Agencies

**The problem:** A 12-person design agency I know was spending 6 hours/week matching Stripe payouts to QuickBooks invoices, chasing failed payments, and sending reminders.

**My solution:** A scheduled Cloudflare Worker (runs daily at 2 AM UTC) that:
1. Pulls settled charges from Stripe via webhook-verified events stored in D1
2. Matches to QuickBooks invoices by `metadata.invoice_id`
3. Updates QB status via OAuth2 token refresh flow
4. Sends Slack alerts for discrepancies > $5 or failed payments > 3 days old
5. Auto-generates retry invoices for failed charges with idempotency keys

**Tech stack:** TypeScript, Cloudflare Workers + D1 (SQLite), Hono for routing, Stripe + QuickBooks SDKs.

**Revenue model:** $197 setup + $97/month maintenance. 3 agency clients. $488/month pure profit (Workers free tier covers it).

**The critical detail:** QuickBooks OAuth tokens expire every 180 days. I built a self-healing refresh flow that emails the agency admin 14 days before expiry with a one-click re-auth link. Zero manual intervention in 14 months.

**Trade-off:** This only works for agencies on Stripe + QuickBooks Online. I've had 5 prospects on Square/Xero or PayPal/FreshBooks. Turning them down hurts, but supporting every combination would explode the codebase.

---

## Hustle #3: Amazon FBA Reimbursement Auditor

**The problem:** Amazon loses/damages inventory in warehouses. They owe sellers money but rarely auto-refund. Manual auditing takes 10+ hours/month per seller.

**My solution:** A Python script (packaged as a Docker container) that:
1. Pulls `INVENTORY_EVENTS` and `FBA_INVENTORY_REIMBURSEMENT` reports via SP-API
2. Cross-references `QuantityReceived` vs `QuantityShipped` per shipment
3. Flags discrepancies > 2 units or > $50 value
4. Generates pre-filled `POST /reimbursements/claims` payloads
5. Outputs a CSV the seller uploads via Seller Central bulk claim tool

**Tech stack:** Python 3.11, `sp-api` wrapper, Pandas for reconciliation logic, Typer for CLI, GitHub Actions for scheduled runs (pushes results to private Gist).

**Revenue model:** $297 one-time for the tool + docs, or 15% of recovered funds (capped at $500/claim). 41 buyers, 6 on revenue-share. ~$2,100/month blended.

**A real recovery example:** One client had 347 units "lost" across 12 shipments over 18 months. Tool flagged $12,840 in eligible claims. Amazon approved $11,200. My cut: $1,680. Their ROI: 37x.

**The catch:** SP-API rate limits are brutal (1 request/second for most endpoints). A full audit for a 5,000-SKU account takes 3.5 hours. I built incremental checkpointing so it can resume, but it's still slow. I'm rewriting the reconciliation engine in Rust to parallelize — but that's a 40-hour refactor I keep postponing.

---

## The Meta Pattern

All three surviving hustles share three traits:

1. **They solve a boring, high-frequency problem** — not "AI content generation" but "match Stripe payouts to QB invoices every night"
2. **They integrate with official APIs** — no scraping, no browser automation, no platform risk
3. **They have a clear "done" state** — the output is a file, a webhook, a Slack message. Not a dashboard people have to log into.

The failed hustle violated all three.

---
