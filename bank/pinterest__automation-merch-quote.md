# Automation merch quote

# How I Automated Merch Quote Generation (And Cut Turnaround From 48 Hours to 4 Minutes)

I run a small print-on-demand shop. For two years, every quote request meant opening a spreadsheet, pulling unit costs from three different supplier tabs, adding decoration fees, shipping, and margin, then typing it back into an email. Each quote took 15-20 minutes. With 30-40 requests a week, that was a full day lost.

Now quotes go out in under 4 minutes. Here's the system.

## What I Actually Automated

Not the entire sales process. Just the math and the formatting. A customer sends me a request like "50 shirts, 2 colors, front and back print, shipping to Austin." I paste that into a form. The system returns a branded PDF quote with line-item pricing, turnaround estimate, and a payment link.

## The Stack

- **Tally** (free) — intake form. Fields: item type, quantity, print locations, colors, destination zip.
- **Make.com** — connects everything. I use the free tier (1,000 ops/month; I run about 340).
- **Google Sheets** — pricing matrix. One tab per supplier, rows for quantity breaks, columns for decoration type.
- **DocuSign or PandaDoc alternative:** I use **CraftMyPDF** ($9/mo) to generate the PDF from a template.
- **Stripe** — payment link generated automatically, embedded in the quote.

## The Logic (The Part That Matters)

The Make.com scenario does five things in sequence:

1. **Parse the intake** — quantity, item, locations, zip code.
2. **Look up base cost** — VLOOKUP against the pricing matrix by quantity break. Shirts at 50 units pull from the "25-74" tier.
3. **Calculate decoration** — front print = $2.50/unit, back = $2.00, sleeve = $1.50. These are flat fees I negotiated with my printer, stored in a lookup table.
4. **Add shipping** — zip code prefix maps to a zone (1-6), which maps to a flat rate. I keep a 200-row zip-to-zone table.
5. **Apply margin** — cost × 1.4 (my 40% markup). Then round up to the nearest $5 for clean pricing.

The whole calculation takes about 1.2 seconds. CraftMyPDF renders the PDF in another 2 seconds. Stripe link generation is instant.

## What I Did Not Automate (And Why)

**Artwork proofing.** Every quote includes "design pending" language. I still review files manually because automated preflight (checking DPI, bleed, color mode) missed a 72 DPI logo once that cost me $180 in reprint fees. Not worth the risk.

**Custom items outside the matrix.** Hoodies with embroidery, specialty fabrics, anything with 3+ print locations. These get flagged to my inbox for manual quoting. About 15% of requests fall here.

## Honest Limitation

The system breaks when suppliers change pricing. My matrix is a Google Sheet I update manually. Last quarter, my main printer raised base shirt costs by $0.40/unit and I didn't catch it for 11 days. I underquoted 23 orders during that window. Lost roughly $340 in margin. Now I calendar a weekly 10-minute pricing audit every Monday morning. It's not glamorous but it's the fix.

## Results After 6 Months

- Average quote turnaround: 18 minutes → 4 minutes
- Quotes sent per week: 30 → 52 (same hours, more output)
- Close rate: 38% → 51% (faster quotes win more jobs)
- Cost of tools: $9/month

The biggest win wasn't time. It was consistency. Every quote now has the same professional layout, same payment terms, same turnaround language. No more "I forgot to mention shipping on that one."

If you're quoting merch manually, start with the pricing matrix. That spreadsheet is the engine. Automate the math second. Automate the PDF third. Everything else is optional.
