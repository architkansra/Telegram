# Automation merch quote

# Automating Merch Quote Requests: How I Cut Supplier Back-and-Forth From 3 Days to 20 Minutes

I run a small merch operation — mostly apparel and drinkware for niche communities — and for the first two years, getting quotes was the part I dreaded most. Every new product meant emailing 6-8 suppliers, waiting 24-48 hours for replies, then manually copying prices, MOQs, and lead times into a spreadsheet. Three days of dead time before I could even decide whether a product was worth making.

I automated the quote-request pipeline last year. It now takes about 20 minutes of my time per product, and the rest runs without me. Here's the exact setup.

## The Problem With Manual Quoting

Manual quoting has three failure modes I kept hitting:

1. **Inconsistent inputs.** I'd ask Supplier A for "100 black tees, front print, 2-color" and Supplier B for "100 black t-shirts with logo" — different phrasing, different answers, incomparable quotes.
2. **Lost threads.** A supplier would reply with a question ("what's the print size?"), I'd answer, they'd go quiet, and I'd forget to follow up. That's a dead lead I paid for with my time.
3. **No memory.** Six months later I'd re-quote the same product and not remember what I paid last time. No baseline to negotiate against.

## The Automated Pipeline

### Step 1: A Standardized Quote Form (Google Forms + Sheets)

I built one Google Form with fixed fields: product type, quantity tiers (100 / 250 / 500 / 1000), material, print method, print locations, colors, packaging, and ship-to ZIP. Every supplier gets the identical spec. This alone fixed the comparability problem.

The form feeds a Google Sheet via the native response destination. Each row is one quote request.

### Step 2: Auto-Email to Suppliers (Make.com)

I use Make.com (formerly Integromat) with a scenario triggered by new rows in the sheet. When I submit the form, Make sends a templated email to each supplier in my list with the spec pulled from the row. The template is plain text — no fancy HTML — because suppliers' spam filters hate formatted emails from unknown senders.

Key detail: I include a reply-to address that's a dedicated inbox (quotes@mydomain.com), not my personal email. This keeps supplier replies out of my main inbox and makes them easy to filter.

### Step 3: Reply Parsing and Logging (Gmail + Make + Sheets)

This is the part that took the most iteration. Supplier replies come in free-form. I use Make's Gmail module to watch the quotes inbox, then pass each reply through a small OpenAI API call (GPT-4o-mini, ~$0.001 per reply) with a prompt that extracts: unit price at each quantity tier, MOQ, lead time, shipping cost, and any caveats. The extracted fields get written back to the sheet as a new row linked to the original request ID.

Accuracy is around 85-90%. The remaining 10-15% need manual cleanup — usually when a supplier sends a PDF quote or a price table image. I handle those by hand, about 2-3 per batch.

### Step 4: Follow-Up Automation

If a supplier hasn't replied in 72 hours, Make sends a single follow-up email. If still no reply after another 72 hours, the row gets flagged "no response" and I drop them from that round. I do not send a third email — chasing harder than that damages the relationship and the reply rate on third emails is under 5% in my experience.

### Step 5: Comparison Dashboard

The sheet has a pivot view that shows, per product, the lowest unit cost at each quantity tier across all responding suppliers, plus lead time and shipping. I can see at a glance whether a product clears my margin target (I need 3.5x cost-to-retail minimum) and which supplier wins.

## The Numbers

- Setup time: about 12 hours total, spread over a weekend.
- Per-product time now: ~20 minutes (fill form, review parsed replies, handle 2-3 manual PDFs).
- Suppliers in rotation: 14 (8 domestic, 6 overseas).
- Average response rate: 65% within 72 hours.
- Cost: Make.com Core plan ($9/mo) + OpenAI API (~$3/mo at my volume) + Google Workspace ($6/mo). Total ~$18/mo.

## The Honest Trade-Off

The limitation: this system optimizes for *speed and comparability*, not for *relationship*. My best supplier — the one who'll rush a 200-unit order when I'm in a bind — came from a 45-minute phone call, not a form email. Automated quoting gets me to a decision fast, but the suppliers I actually depend on long-term are the ones I've talked to. I use the automation to filter the field down to 2-3 candidates, then I pick up the phone for the final call. If I let the spreadsheet make the final decision, I'd save 10 minutes and lose the supplier who saves me when things go wrong.

## Quick-Start Checklist

1. Write your quote spec as a fixed form — no free-text fields for critical specs.
2. Pick one reply-to inbox and route all supplier mail there.
3. Start with Make.com's free tier (1,000 ops/mo) before paying.
4. Add the AI parsing step only after you've manually processed 20+ replies and know the patterns.
5. Keep a "preferred suppliers" tab separate from the auto-generated comparison — that's where relationships live.
