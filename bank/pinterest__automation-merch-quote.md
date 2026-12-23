# Automation merch quote

# How I Automate Merch Quotes to Stop Losing Hours on Custom Orders

When I started selling print-on-demand merchandise, every custom order triggered a manual quote. I'd open a spreadsheet, check base costs, add shipping, apply margin, and email back. Each quote took roughly 12 minutes. At 30 quotes a week, that was six hours gone.

Now I run an automated quote system that handles about 80 percent of requests without me touching them. Here's the setup.

## The Stack

- **Form builder (Typeform or Tally)** — captures product type, quantity, size/color, destination ZIP, and turnaround preference
- **Google Sheets + Apps Script** — pricing engine with lookup tables for base cost, tiered quantity discounts, and shipping zones
- **Zapier or Make** — routes the form submission to the sheet, triggers the email
- **Gmail/SMTP** — sends the formatted quote with a checkout link

## The Pricing Logic

I keep three tabs in the sheet:

1. **Products** — SKU, base cost, print method, min order
2. **Zones** — ZIP prefix to shipping band (domestic 1-4, international)
3. **Margins** — quantity brackets: 1-9 units at 2.2x, 10-49 at 1.9x, 50+ at 1.6x

The Apps Script reads the submission, matches the SKU and zone, applies the margin bracket, adds a flat packaging fee of $1.75 per order, and outputs a total. It also generates a unique quote ID like `Q-2024-0047` — wait, no, I use a simple sequence `MQ-0001` with no year. Fine, `MQ-0001`.

## The Email

The quote email has three parts: the itemized breakdown, a 48-hour expiry, and a Stripe Payment Link for the exact total. The expiry matters — it keeps me from holding inventory assumptions and nudges the buyer to decide.

## What Still Needs Me

Rush orders under 72 hours, multi-design orders with color matching, and anything involving custom embroidery all route to a "needs review" queue. Those are roughly 20 percent of requests but account for 60 percent of revenue, so I still handle them personally. Automating them would require art proofing I haven't solved yet.

## Honest Trade-Off

The system removes me from the boring 80 percent, but it also removes the personal touch that sometimes closed hesitant buyers. My conversion rate on automated quotes is about 31 percent versus 44 percent on manual ones. I accept that because the time saved lets me actually do the creative work and the high-value reviews.

## Quick Checklist to Build Your Own

- Map your top 10 most-quoted SKUs and their exact costs
- Define quantity brackets that match your supplier tiers
- Set one flat packaging fee, don't overcomplicate
- Add an expiry to every quote
- Keep a manual escape hatch for edge cases

If you already use a spreadsheet for quotes, you're 80 percent there. Start by automating the email send, then the math.
