# Automation merch quote

# Building an Automated Merch Quote System That Actually Works

I spent three months manually quoting merch orders for a print-on-demand client before I snapped and built something that does it in seconds. Here's the system.

## The Problem I Was Solving

Every inquiry came through email or DM: "What's 50 shirts, front print only, navy, sizes S-2XL?" Then I'd open three supplier tabs, calculate base costs, add markup, factor in shipping tiers, format a PDF, send it, wait for revisions, repeat. Twenty minutes per quote. Most never converted.

## The Stack That Works

**Airtable** as the database — one table for products (base costs per supplier, size upcharges, print location multipliers), one for quotes (client info, line items, calculated totals), one for suppliers (shipping matrices, production times, quality notes).

**Make (formerly Integromat)** for the logic layer. Webhook receives the inquiry form → looks up product costs → applies client-specific markup rules → calculates shipping by zip code → generates a branded PDF via PDFMonkey → emails it → logs everything back to Airtable.

**Typeform** on the front end. Conditional logic shows only relevant options: pick "hoodie" and the embroidery field appears; pick "tee" and it hides. No "N/A" fields cluttering the quote.

## The Pricing Logic That Matters

```
Base cost (supplier) × markup tier + size upcharges + print location fees + shipping = subtotal
Subtotal × (1 + platform fee buffer) = client price
```

Markup tiers live in Airtable: 2.2× for new clients, 1.9× for repeat, 1.6× for volume (100+ units). The platform fee buffer (8%) covers Stripe, marketplace fees, chargeback risk — learned that the hard way after three disputed orders ate a month's margin.

Shipping uses Shippo's API for real-time rates. Domestic flat-rate above $150 order value; international calculated per zone. Production time pulls from supplier table: 3-5 days for Printful, 5-7 for Printify Premium, 7-10 for local screen printer.

## The Form That Feeds It

Nine fields. That's it.

1. Product type (dropdown, drives conditional fields)
2. Quantity (number, validates against MOQ)
3. Sizes (multi-select with quantity per size)
4. Print locations (checkboxes: front, back, sleeve, tag)
5. Colors (max 3, each adds setup fee)
6. File upload (Google Drive folder, auto-renames with quote ID)
7. Ship-to zip (for rate calculation)
8. Client tier (hidden, pre-filled from CRM tag)
9. Notes (text, optional)

Submission triggers the webhook. Quote ID format: `Q-{YYYYMMDD}-{4digit}`. Client gets PDF in under 90 seconds.

## Where It Breaks

**Color matching.** The system quotes standard CMYK. If a client needs Pantone matching or neon inks, the base cost jumps 40-60% and production time doubles. I added a "specialty ink" checkbox that flags the quote for manual review — but clients still miss it. About 12% of quotes need manual correction after the fact.

**Fix I'm testing:** a pre-quote questionnaire that asks "Do you need exact color matching?" before they reach the form. Adds friction but saves rework.

## The Numbers

- **Setup time:** ~40 hours over two weekends
- **Monthly cost:** Airtable Pro ($24) + Make Core ($29) + PDFMonkey ($15) + Shippo ($0-10) = ~$78
- **Time per quote:** 90 seconds automated vs 20 minutes manual
- **Conversion rate:** 34% (was 28% — speed matters)
- **Error rate:** 3% (was 15% — mostly size/color mismatches)

## One Thing I'd Do Differently

Start with the supplier database, not the form. I built the front end first, then realized Printful's API doesn't expose size upcharges cleanly — had to scrape their CSV exports monthly. Screen printer pricing lives in a shared Google Sheet they update quarterly. Normalizing three different data structures into one Airtable base took longer than the automation itself.

If you're building this: map every supplier's pricing schema before you write a single scenario. The automation is easy. The data hygiene is the work.
