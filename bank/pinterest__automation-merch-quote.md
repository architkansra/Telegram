# Automation merch quote

# How I Automated My Merch Quote Workflow (And Cut 3 Hours Per Order)

I used to quote custom merch jobs by hand — paste the SKU into three supplier portals, screenshot pricing, build a spreadsheet row, then email the client. Forty minutes per quote, minimum. Now a Zapier webhook does 90% of it in under ninety seconds.

Here's the exact stack.

## The Setup

**Tools:** Zapier (Starter plan), Airtable, Printful API, a Google Form, and a simple Google Sheets template.

**Trigger:** A client submits a Google Form with product type, quantity, color count, and decoration method. That form writes to an Airtable base I named "Quote Intake."

**Step 1 — Auto-enrich the row.** Zapier watches Airtable. On new record, it calls the Printful API with the product SKU and quantity, pulls live base cost plus shipping estimate, and writes both numbers back into the Airtable row. This replaces the manual portal copy-paste.

**Step 2 — Margin calc.** Airtable formula field: `(BaseCost + Shipping) * 1.35` gives me a 35% margin floor. A second column, "Client Quote," is where I override when the job needs rush handling or complex art. About 60% of jobs ship at the formula price untouched.

**Step 3 — Draft email.** Zapier generates a Gmail draft with subject line "Your merch quote — [Product] x [Qty]" and a body pulling Airtable fields: item, quantity, unit price, total, turnaround (I hard-code "10-12 business days" as default), and a Stripe payment link placeholder. Draft, not send — I review before it goes out.

**Step 4 — Log.** A final Zap appends the quote to a Google Sheet running yearly revenue tracking. One row per quote, timestamped by Zapier's built-in date (no manual entry).

## The Time Math

Before: 40 min/quote × 12 quotes/week = 8 hours. After: review-and-send averages 3 min/quote = 36 min/week. That's roughly 7.5 hours back.

## The Honest Limitation

This breaks on anything non-standard. Embroidery with 8+ colors, multi-location prints, or odd sizes (XXL tall, youth cuts) don't map cleanly to Printful's API fields, and I still quote those by hand. Also, if Printful's API rate-limits during peak hours, the Zap stalls silently — I caught a stalled quote three weeks in because no draft appeared in Gmail. I now get a Slack ping on Zap failure, which has caught two more since.

## If You Build This

Start with just Step 1 and Step 2. Add Step 3 only after you trust the margin numbers for two full weeks. Step 4 is nice-to-have; skip it if your sheet discipline is already good.

Total build time for me: about 90 minutes, mostly mapping API fields. Monthly cost: Zapier Starter ($20) + Airtable free tier. ROI paid back in the first week.
