# Automation merch quote

# How I Automated Merch Quote Generation (And Cut Response Time From 2 Days to 4 Minutes)

I run a small custom merchandise operation — mostly event apparel, branded drinkware, and the occasional bulk order of tote bags. For the first two years, every quote was a manual affair: open the inquiry email, look up blank costs, calculate decoration charges, factor shipping, and reply. Each one took 12 to 18 minutes. Worse, I'd often lose the customer during that gap because a competitor replied faster.

Here's the system I built to automate 90% of it, the exact tools involved, and where it still breaks.

## The Problem With Manual Merch Quotes

A merch quote has six moving parts:

1. Blank garment or product cost (varies by supplier, size, color)
2. Decoration method (screen print, embroidery, DTF, laser engraving)
3. Setup fees (screens, digitizing)
4. Quantity breaks
5. Shipping (often the hardest part to estimate)
6. Turnaround surcharge (rush vs standard)

Multiply those variables across 40+ products and the mental math becomes exhausting. I was quoting $1,200 orders while still wearing my morning coffee.

## The Stack I Chose

I didn't build anything from scratch. I stitched together three tools:

- **Google Sheets** as the pricing database — one tab per supplier, columns for SKU, base cost, color, size, and minimums
- **Make.com** (formerly Integromat) as the automation engine — reads the inquiry, looks up costs, calculates, drafts the reply
- **Stripe** for payment links once the quote is approved

Total monthly cost: about $29 for Make.com's starter plan. Sheets and Stripe are free at my volume.

## How the Automation Actually Works

**Step 1: Inquiry capture.** I use a simple form on my site (Tally, free tier) that collects product type, quantity, decoration method, zip code, and deadline. Every submission writes a row to a Google Sheet called "Quote Inbox."

**Step 2: Trigger.** Make.com watches that sheet. When a new row appears, it fires a scenario.

**Step 3: Cost lookup.** The scenario uses a Google Sheets "Search Rows" module to find the matching blank product in my supplier database. If the customer wants 200 navy Gildan 5000 tees, it pulls the base cost per unit at that quantity tier.

**Step 4: Decoration calculation.** This is where I had to hardcode logic. A screen print on 200 shirts at 1-color front is $0.85 per unit plus a $25 screen setup. DTF is $2.10 per unit flat. Embroidery is $3.50 per 10,000 stitches. I built a lookup table in Sheets with formulas, and Make.com reads the result based on the decoration method the customer selected.

**Step 5: Shipping estimate.** I use a rough formula: weight per unit × quantity × $0.45 per pound + $8 handling. It's not exact, but it's within 5% of actual FedEx rates 90% of the time. I add a small buffer line item labeled "shipping estimate" so the customer understands it may adjust.

**Step 6: Margin.** I apply a flat 40% markup on total cost. That's my number — yours will differ based on your market and overhead.

**Step 7: Output.** Make.com generates a Google Doc quote using a template, fills in all the line items, and emails it to the customer from my address. It also sends me a Slack notification with the total so I can glance at it before it goes out.

## The Results

- Average quote turnaround: **4 minutes** (mostly waiting for Make.com's polling interval)
- Manual quotes I still send: roughly 10% — rush orders with custom decoration not in my lookup table, and orders over 1,000 units where I negotiate with suppliers
- Hours saved per week: about 6, which I reinvested into design work

## The Honest Limitation

The system breaks on edge cases. Last month a customer wanted 300 shirts with a 6-color design on the front AND back. My automation quoted it as a 1-color front print because the form didn't capture back-print details. I caught it before sending, but only because I glanced at the Slack notification. The fix would be a more sophisticated form with conditional logic — but every added field reduces form completion rates. I'm still deciding whether the trade-off is worth it.

## Where to Start

If you're doing fewer than 15 quotes a month, this system is overkill. Just use a spreadsheet template and reply manually. But past 20 quotes a month, the time savings are immediate and the error rate drops because the math is consistent every single time.

The hardest part isn't the automation — it's building the pricing database accurately. Spend a weekend getting your supplier costs right before you wire anything up. Bad inputs make a very fast machine produce very wrong quotes.
