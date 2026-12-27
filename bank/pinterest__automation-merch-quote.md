# Automation merch quote

# How I Automated Merch Quotes So I Stop Losing 90 Minutes Per Order

I sell custom merchandise—mugs, tees, stickers, the usual POD catalog—and for two years I priced every order by hand. Then I noticed I was spending about 90 minutes per quote on back-and-forth emails, margin math, and "can you do 50 units cheaper?" negotiations. That's not a business, that's a help desk.

Here's the exact automation stack I built, what it costs, and the one trade-off I still haven't solved.

## The old manual flow (and where time leaked)

A typical quote request arrived by email or DM. I'd open my cost spreadsheet, look up the blank cost, add decoration fee, shipping, packaging, and a target margin (I aim for 40% on soft goods, 35% on hard goods). Then I'd format a PDF, attach mockups, and send. If they wanted a tiered quote—25 / 50 / 100 units—I'd run it three times. Average: 45–90 minutes. Multiply by 20+ requests a week and that's a full workday gone.

The leak was never the math. It was the *re-entry*: copying numbers between email, spreadsheet, and mockup tool, then reformatting.

## What I automated

**1. A single intake form.** I built a form (Typeform, $25/mo on the basic plan) with these fields: product type, quantity, decoration method (screen print, DTG, embroidery, laser), number of colors, ship-to country, and deadline. Everything I need to price lives in those seven answers. No more email archaeology.

**2. A quote calculator in Google Sheets.** One tab is my cost matrix: blank cost per SKU by tier, decoration fee per method per color, shipping by country band. A second tab is the quote builder with VLOOKUPs pulling from the matrix. Formula skeleton:

```
=VLOOKUP(product, CostMatrix, 2, FALSE) * (1 + decoration_rate) + shipping_band
```

Then a margin check: `=IF(margin < 0.35, "REPRICE", "OK")`. If margin drops below 35%, the cell flags red and I don't send the quote until I adjust.

**3. Zapier glue.** Form submission → new row in Sheets → generates a PDF via a Google Doc template (merged with Apps Script) → emails the PDF to the customer with a 48-hour validity note. Total Zapier cost: ~$20/mo on the Starter plan. End-to-end time: about 3 seconds after submit.

**4. Mockup generation.** This is where I saved the most. I use Printful's mockup generator API for blank products and overlay the customer's design via a pre-set template. For non-POD items I keep a folder of 12 standardized mockup PSDs and swap the design layer manually—about 2 minutes per quote instead of 15.

**5. Follow-up sequence.** If no reply in 48 hours, an automated email goes out with a slightly lower tier price and a deadline. If still no reply in 7 days, it drops into a "nurture" tag in my email tool. I recover roughly 1 in 6 dead quotes this way.

## Numbers after 3 months

- Quote turnaround: 90 min → under 4 min (mostly mockup time)
- Requests handled per week: 20 → 45 without adding hours
- Conversion rate on quotes: 22% → 31% (faster response wins deals)
- Monthly tooling cost: ~$55 (Typeform + Zapier) plus existing Sheets/Printful
- Payback: the first week

## The honest limitation

The system breaks the moment a customer asks for something off-menu. A request like "can you print on the inside of the collar?" or "what about 37 units with mixed colors?" has no row in my matrix. I still handle those by hand—about 15% of requests—and I've learned to quote those at a flat premium (+20% over the standard tier) so I'm compensated for the manual work instead of resenting it.

Also: my margin floor is hardcoded at 35%. That's conservative for a reason—I've been burned by shipping cost spikes and customs fees on international orders. If your supplier costs are stable and predictable, you might drop that floor to 30% and win more price-sensitive deals.

## If you build this yourself

Start with the intake form and the cost matrix. Don't touch Zapier until the Sheet logic is solid—automating a broken calculator just sends wrong quotes faster. Test with 10 fake orders across your full product range before going live. And keep one manual escape hatch for weird requests; a 100% automated system with no fallback will eventually quote a $400 order at $40 because of a lookup error you didn't catch.

That's the system. Boring infrastructure, real hours back.
