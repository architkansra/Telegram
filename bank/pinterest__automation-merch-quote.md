# Automation merch quote

# How I Automated Merch Quotes and Stopped Losing an Hour Per Order

I run a small print-on-demand shop that handles about 40 custom orders a month. For two years, every quote was manual: open a spreadsheet, look up blank cost, add print cost, apply markup, check shipping, type it into an email. Each one took 10 to 15 minutes. That is roughly 8 to 10 hours a month spent doing arithmetic I could trust a machine with.

The turning point was not a fancy platform. It was a Google Sheet with formulas and a simple intake form. Here is the exact setup.

## The intake form

I use a Google Form embedded on my order page. Five fields: name, email, quantity, garment type (dropdown: tee, hoodie, tote, hat), and number of print locations (1, 2, or 3). That is it. When someone submits, a row drops into a sheet automatically.

## The quote calculator

In the same sheet, I built a lookup table with four columns: garment type, blank cost, base print cost per location, and minimum order quantity. The quote formula does this in order:

1. Look up blank cost by garment type and quantity tier.
2. Multiply print locations by base print cost, then apply a volume discount of 8 percent at 24 units and 15 percent at 48 units.
3. Add a flat $3.50 handling fee.
4. Multiply the subtotal by 1.45 for a 45 percent markup.
5. Add shipping based on a lookup table by quantity band (1–5, 6–12, 13–24, 25+).

The whole formula is one cell. A new submission row auto-fills the formula down because I set up an array formula across the full column range. No manual copy-paste.

## The output

A second sheet tab reads the calculated row and builds a clean quote text using CONCATENATE. I then copy that into an email template. Total time per quote dropped from 12 minutes to about 90 seconds. The only manual step is sending the email, which I have not automated because I want to review each quote before it goes out.

## The honest trade-off

The limitation is real: the system cannot handle mixed orders. If someone wants 12 tees and 6 hoodies in one request, the formula breaks because it assumes one garment type per row. I handle those by splitting them into two form submissions and combining the totals manually. About 6 orders a month hit this edge case, and it costs me an extra 5 minutes each. For the volume I do, that trade-off is worth the simplicity of a single-formula sheet over a custom app.

If you are quoting merch by hand, start with the form plus one calculator sheet. You do not need Zapier, Airtable, or a developer. You need a lookup table and the discipline to keep your blank costs updated when suppliers change prices.
