# Automation merch quote

# Automating Merch Quotes Without Losing the Human Touch

I used to answer every hoodie, tote bag, and sticker quote by hand. After the third “Can you do 72 shirts with a two-color back print?” email in one afternoon, I built a small quoting system that handles the repeatable math while I keep judgment calls for the weird requests.

## The Stack I Use

- **Tally** for the intake form
- **Google Sheets** for the pricing table
- **Google Apps Script** for quote email generation
- **Canva** for the quote PDF template
- **Gmail** for sending the final quote

## My Pricing Table Setup

I keep one sheet tab called `Costs` with 14 products. Each row stores:

- Blank garment cost
- Print cost per location
- Setup fee
- Minimum quantity
- Quantity break tiers: `12–47`, `48–95`, `96+`

For standard screen printing, I use a 2.2x markup on blank cost, $1.25 per print location, and a $35 setup fee. Shipping is estimated by ZIP code zone, not exact carrier rates, so the quote stays fast.

## The Workflow

1. A customer fills out the Tally form with product, quantity, print locations, colors, and ship-to ZIP.
2. Tally drops the response into Google Sheets.
3. Sheet formulas pull the correct product cost, apply the quantity break, add print locations, setup fee, and estimated shipping.
4. Apps Script creates a draft email with the quote total and a Canva PDF link.
5. I review the draft before sending.

That review step matters. I check color count, garment availability, and whether the design has gradients or tiny text that may need a different process.

## Example Quote Math

For 72 cotton tees with one front print:

- Blank cost: `$6.40` each
- Markup: `2.2x`
- Print cost: `$1.25`
- Setup fee: `$35` divided across 72 units = `$0.49`
- Estimated shipping: `$1.10` per unit

Final quoted price: about `$17.20` per shirt before tax.

## Honest Limitation

This system works well for standard screen-print orders. It does not handle embroidery digitizing, all-over printing, specialty inks, or rush production. Those still need a manual quote because the cost depends on artwork details that a form cannot judge accurately. I also cap automated quotes at 500 units; larger orders get a separate review so I do not accidentally underprice freight or inventory constraints.
