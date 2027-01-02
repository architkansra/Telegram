# Automation merch quote

# How I Automated Merch Quotes From 40 Minutes to Under 5

A custom merchandise quote used to eat my afternoon. A customer would send a vague "how much for 200 hoodies?" email, and I'd spend the next 40 minutes pulling supplier price sheets, applying tiered discounts, checking decoration costs, and formatting a PDF. By the time I replied, half of them had gone quiet.

So I built a quote calculator that does the math for me. Here's the exact setup, what it cost, and the one limitation I still live with.

## What the automation actually does

It's a four-step pipeline:

1. Customer fills a form with quantity, garment, decoration type, and ship-to ZIP.
2. A spreadsheet looks up unit cost, decoration cost, and freight.
3. Tiered pricing rules apply automatically.
4. A formatted PDF quote emails itself to the customer and logs the lead in my CRM.

Total human time per quote: under five minutes, mostly to review the PDF before it sends.

## The tools

- **Form:** Typeform ($25/mo) with conditional logic so hoodies show hoodies-only fields.
- **Lookup engine:** Google Sheets with `VLOOKUP` against a supplier price table I refresh quarterly.
- **Automation glue:** Zapier (free tier handles ~100 quotes/month; I'm on the $19.99 starter plan).
- **PDF generation:** PandaDoc free tier, template locked to my brand.
- **CRM log:** a single Google Sheet tab that Zapier appends to.

No custom code. I'm not a developer, and that was the point.

## The pricing logic I automated

This is the part that actually saves time. My supplier sheet has columns: `garment_sku`, `qty_min`, `qty_max`, `unit_cost`, `deco_flat`, `deco_per_unit`. The quote sheet runs three calculations:

- **Unit total** = `unit_cost × quantity`
- **Decoration total** = `deco_flat + (deco_per_unit × quantity)`
- **Subtotal** = unit total + decoration total

Then tiered margin: 45% margin under 100 units, 38% at 100–499, 32% at 500+. A single `IF` chain in Sheets handles it. Freight pulls from a flat table by ZIP prefix — I don't do live carrier rates because the variation wasn't worth the complexity.

## Setup steps, in order

1. Build the supplier price table first. Get it right once; everything downstream depends on it.
2. Write the quote formula sheet with named ranges so Zapier can map fields cleanly.
3. Create the Typeform with required fields only — quantity, SKU, decoration, ZIP. Every extra field lowers completion rate.
4. Wire Zapier: Typeform → Sheets (append row) → PandaDoc (create document from template) → Gmail (send).
5. Test with 10 fake quotes before going live. I caught a margin formula error on quote #7.

## The honest limitation

Freight is my weak point. I use flat ZIP-prefix rates instead of live carrier pricing, so on odd shipments — rural Alaska, oversize boxes — I eat the difference. I revisit the freight table every quarter and add a manual override field in the form for edge cases. It's not elegant, but it's the trade-off that kept the whole system buildable in a weekend.

## Results after the first month

Quote turnaround dropped from ~40 minutes to under 5. Response rate on quotes went from roughly 30% to 62%, mostly because customers got a number while they were still thinking about it. I still review every PDF before send — that's the human step I kept on purpose.

## Pinterest pin angle

**Headline:** "I Automated My Merch Quotes (40 Min → 5 Min)"
**Subtext:** "No code. Google Sheets + Zapier + Typeform."
**Visual:** before/after split — messy spreadsheet vs. clean PDF quote.
**CTA:** "Save this for your next merch drop."
