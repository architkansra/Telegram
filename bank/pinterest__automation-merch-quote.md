# Automation merch quote

# Automating Merch Quotes: The Workflow That Cut My Quote Time From 30 Minutes to 4

I run a small custom merchandise shop. For the first two years, every quote was manual: open the supplier portal, plug in sizes, quantities, colors, shipping zone, then copy the result into a spreadsheet, then into an email. Thirty minutes per quote, sometimes more when the client wanted three colorways compared. I was losing deals because I couldn't reply fast enough.

Here's the exact automation I built. It's not fancy. It just removes the human middleman between "client asks" and "client gets a number."

## The Stack

- **Typeform** for intake (free tier, 10 questions max, enough for size breakdowns)
- **Zapier** (core plan, $19.99/mo) connecting Typeform → Google Sheets → email
- **A Google Sheet** with pre-built price matrices per supplier
- **Gmail** with a templated reply

Total cost: about $20/month. Time to build: one weekend.

## The Flow

1. Client fills the Typeform: product type, quantity, sizes, colors, ship-to zip.
2. Zapier pushes the row into my master sheet, auto-tagging the supplier column based on product type (tees → Supplier A, hats → Supplier B).
3. A VLOOKUP against the price matrix returns unit cost, setup fee, and estimated shipping.
4. Zapier sends me a Slack ping with the computed quote; I review and hit "send" on the Gmail template, which already has the numbers populated.

That's it. The quote itself still gets my eyes, but the math is done.

## The Honest Trade-off

This works beautifully for standard items. It breaks the moment a client asks for something off-menu — embroidered patches on a weird placement, custom packaging, rush turnaround. Those still take me 20-30 minutes and I quote them by hand. Automating the edge cases would mean maintaining a matrix so complex it'd be faster to just quote manually. I accepted the 80/20: automate the common 80, keep the human 20.

## One Number That Matters

Before: ~30 quotes/week max, ~12 hours. After: ~90 quotes/week, ~3 hours. I didn't hire anyone. I just stopped doing arithmetic a machine could do.
