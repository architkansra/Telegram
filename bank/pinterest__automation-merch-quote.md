# Automation merch quote

# How I Automated Merch Quotes That Used to Eat My Evenings

I run a small custom apparel side operation, and quoting used to be the part I dreaded most. A customer would message asking for 48 hoodies with a front print and back print, and I'd spend twenty minutes in a spreadsheet hunting down garment costs, print fees, and shipping. Multiply that by fifteen inquiries a week and I was losing entire evenings to math I could have scripted.

Here's the system I built, the tools I used, and the one trade-off that still bites me sometimes.

## The Problem With Manual Quoting

Every quote touched four different places: my supplier's price sheet (a PDF, of course), a shipping zone table, a decoration cost matrix, and my margin rules. I was the integration layer. Copy a garment cost, paste it, look up the print price, add a shipping estimate, apply markup. One wrong cell and I'd quote $11 instead of $19 and eat the loss on a 48-piece order.

The fix wasn't a smarter spreadsheet. It was making the spreadsheet talk to itself.

## The Stack I Actually Use

I kept it deliberately boring. No custom code, no SaaS subscriptions beyond what I already paid for.

- **Google Sheets** as the single source of truth. One tab for garment costs, one for print tiers, one for shipping zones, one for margin rules.
- **Make.com** (formerly Integromat) as the glue. A free tier handles my volume fine.
- **A simple form** via Typeform on my site where customers enter quantity, garment type, decoration areas, and zip code.
- **Gmail** for the outgoing quote email.

Make.com watches the Typeform submissions. When one arrives, it runs a sequence: look up the garment cost by SKU, match the quantity to the correct print tier, pull the shipping zone from the zip code, apply my margin multiplier, and drop a formatted quote into a Gmail draft. I review and hit send. Total automation time: about eight seconds per quote.

## The Decoration Matrix Trick

The hardest part was print pricing because it's tiered and multiplies across locations. Front print only is one price. Front plus back is another. Add a sleeve and it jumps again.

I solved this with a simple lookup table. Each row is a combination key: `HOODIE-2-LOC` means hoodie, two print locations. The column holds the per-unit decoration price. Make.com concatenates the garment type and location count into a key, looks it up, and multiplies by quantity. Ugly but reliable. I spent one Saturday building the table and haven't touched it since.

## Shipping: The Part I Got Wrong First

I originally tried to pull live shipping rates through a carrier API. The quotes came back accurate but the complexity was a nightmare. Rate shopping, residential vs commercial surcharges, dimensional weight. I abandoned it after two weeks.

Instead I use flat zone-based estimates. I grouped the country into five zones based on historical averages from my last forty orders. Zone 1 is $8.50, Zone 5 is $22.00. I overestimate slightly and refund the difference if the actual cost is lower. Customers rarely complain about a small refund. They complain loudly about a surcharge after the fact.

## The Honest Trade-Off

Here's where I'll be straight with you. The system quotes fast but it quotes blindly. It doesn't know that a particular customer ordered before and got a loyalty discount. It doesn't know that I'm running low on a specific garment color and need to steer them toward black. It doesn't know that the supplier just raised hoodie prices and my cost tab is three days stale.

I catch most of this during my review step before sending. But I've sent two quotes in the last few months that were wrong because I didn't check the cost tab against the supplier's latest email. One cost me $34 on an order. The automation saved me hundreds of hours, but it also removed the friction that used to make me double-check every number.

## What I'd Tell Someone Starting From Scratch

Build the cost table first. Everything else depends on it. Start with one garment type, one print option, one shipping zone. Get one quote flowing end to end before adding complexity. And keep a manual review step. The ten seconds it takes to glance at a draft quote has saved me more money than the automation itself.

If you're already using Make.com or Zapier for anything else, this slots right in. If you're starting fresh, the learning curve is a weekend. The payback is permanent.
