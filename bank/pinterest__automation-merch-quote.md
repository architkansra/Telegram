# Automation merch quote

# How I Automate Merch Quotes Without Losing the Human Touch

I used to spend entire afternoons turning “Can you quote 72 hoodies with a two-color front print?” into a number. The math was never the hard part; the hard part was chasing missing details, rebuilding the same spreadsheet, and hoping I didn’t fat-finger a digit that would turn a profitable order into a donation.

Now most of my standard merchandise quotes leave my inbox in under five minutes. The workflow is simple enough to run from a phone, and it still leaves room for judgment when a request is weird.

## The problem I was actually solving

Most quote requests arrive half-finished. Someone knows they want 100 shirts, but not the blank weight, print locations, or ship-to ZIP. If I reply with questions, the lead goes cold. If I guess, I eat the difference.

So I split the process into two lanes:

1. **Standard quotes**: common garments, one to three print locations, quantities from 1 to 500.
2. **Manual quotes**: embroidery with high stitch counts, all-over prints, specialty inks, or anything with a deadline I cannot verify.

The automation only touches lane one. That single decision saved me more time than any tool.

## My stack

- **Google Form** for intake. Required fields: product type, quantity, garment color, print locations, artwork status, ship-to ZIP, requested in-hand date.
- **Airtable** as the quote database and vendor cost table.
- **Zapier** to move form responses into Airtable and trigger the quote email.
- **PandaDoc** for the actual quote document and approval button.
- **Stripe** for the deposit link after approval.

No custom code. If a step needs a developer, I usually skip it.

## The intake form rules that matter

I made three fields mandatory that I used to leave optional:

- **Artwork status**: “ready vector file,” “needs cleanup,” or “not started.”
- **Print locations**: front, back, left chest, sleeve, or “not sure.”
- **Quantity band**: 1–24, 25–49, 50–99, or 100+.

The “not sure” option is intentional. It routes the request to a manual check instead of forcing the customer to pretend they know. I’d rather ask one follow-up than send a wrong quote.

## How the pricing math works

My Airtable quote table pulls from a vendor cost table by SKU and quantity band. A typical calculation looks like this:

- Blank cost per unit: pulled from vendor table
- Decoration cost: **$0.85 per print location per unit**
- Screen setup fee: **$35 per color/location**, waived at 100+ units
- Markup: **2.2×** on blank plus decoration
- Freight estimate: **8% of subtotal**
- Tax: local rate applied at the end

Example: 72 midweight tees, one front print, two ink colors.

- Blank cost: $4.80 × 72 = $345.60
- Decoration: $0.85 × 72 = $61.20
- Setup: $35 × 2 = $70.00
- Subtotal before markup: $476.80
- Marked-up subtotal: $1,048.96
- Freight estimate: $83.92
- Tax at 7%: $79.30
- **Final quote: $1,212.18**

That number is not magic. It is just consistent, which is what makes it useful. Customers stop arguing about price when the math is visible and repeatable.

## The Zapier flow

1. New Google Form response arrives.
2. Zapier creates an Airtable record in the quote table
