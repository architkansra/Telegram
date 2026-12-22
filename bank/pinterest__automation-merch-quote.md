# Automation merch quote

# How I Automated Merch Quotes Down to 90 Seconds

I run a small print-on-demand shop, and for two years my biggest time sink was quoting. A customer would email "50 hoodies, 3 colors, front and back print" and I'd spend 12 minutes digging through supplier price sheets, calculating setup fees, applying my margin, and typing up a PDF. Multiply that by 40 quotes a week and I was losing 8 hours just to math.

So I built an automated quote generator. It's not fancy — no custom code, no SaaS subscription. It's a Google Sheet, a Form, and one Zapier connection. Here's the exact build.

## The stack

- Google Form (customer-facing intake)
- Google Sheet (pricing engine)
- Zapier (moves form responses into the sheet and emails the quote)
- Gmail (delivers the PDF via a template)

Total monthly cost: about $22, all from Zapier's starter tier. Everything else is free.

## Step 1: Build the pricing engine first

Before touching automation, I made one master sheet with every cost I actually pay. Columns: item, base cost at 1 unit, base cost at 25 units, base cost at 50, base cost at 100, print location fee (front, back, sleeve), color count surcharge, and my target margin percentage (I use 45% on blanks, 60% on printed items).

The key move: I used `VLOOKUP` keyed on quantity brackets instead of exact numbers. If someone orders 37 hoodies, the sheet looks up the 25-unit bracket. This alone eliminated 90% of my manual errors because I stopped rounding in my head.

## Step 2: The intake form

My Google Form has exactly 7 fields. More than 7 and people abandon it; fewer and I can't price accurately.

1. Product type (dropdown: tee, hoodie, mug, tote)
2. Quantity
3. Print locations (checkboxes: front, back, left chest, sleeve)
4. Number of colors in the design
5. Garment color (single or mixed — affects blank cost)
6. Rush turnaround (yes/no, adds 25%)
7. Email

I considered adding a field for "design complexity" but it created arguments. I now price complexity into the print location fee instead.

## Step 3: Wire it together

Zapier trigger: new Google Form response. Action 1: create a row in the pricing sheet with the form values mapped to the right columns. The sheet's formulas do the rest — it calculates total cost, applies margin, adds rush fee, and outputs a final quote number plus a line-item breakdown.

Action 2: Zapier sends the row data to a Gmail template that pulls in the breakdown and a payment link. The email goes out within about 90 seconds of form submission. Before, my average response time was 6 hours; now it's under 2 minutes.

## The honest trade-off

The sheet is fragile. If a supplier changes a blank price, I have to update the engine manually, and twice I've sent out quotes at stale prices because I forgot. I now set a calendar reminder to re-verify supplier costs on the first of each month — 15 minutes of review. It's not elegant, but it's cheaper than maintaining a database or paying for merch-specific software, which I priced out at $80-150/month and couldn't justify at my volume.

Also: the form can't handle "weird" orders. Someone wants 24 tees in 4 different colors with a neck label print? They get a "let me check on this one" reply. About 8% of quotes need manual handling. That's fine — those are the complex jobs where I actually add value.

## What changed

Quote volume didn't change much — I still get about 40 requests a week. But my time on quoting dropped from 8 hours to roughly 45 minutes weekly, and my close rate went up about 12% because fast quotes catch people while they're still comparing. The system paid for itself in the first week.
