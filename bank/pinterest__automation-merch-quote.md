# Automation merch quote

# How I Automated Merch Quotes to Stop Losing Hours to Back-and-Forth

I run a small merch shop that sells custom t-shirts, mugs, and tote bags to local bands, small businesses, and event organizers. For the first two years, every quote was a mini project. Someone would email asking "How much for 50 shirts?" and I'd open a spreadsheet, calculate unit cost at that volume, add decoration cost, factor in shipping, remember whether they wanted poly mailers or boxes, and type it all into a reply. Twenty minutes per quote, sometimes forty if the order had multiple items. Half the time the person never responded, which meant that time was just gone.

I fixed this by building a quote form that does the math for me. Here's the exact setup.

## The Form

I use a Typeform (Google Forms or Jotform work fine too) with these fields:

1. **Product type** — dropdown: T-shirt, Hoodie, Mug, Tote, Sticker pack
2. **Quantity** — number field, minimum 1
3. **Decoration method** — dropdown: Screen print (1 color), Screen print (2+ colors), DTG, Embroidery, Sublimation
4. **Number of print locations** — dropdown: Front only, Front + back, Front + back + sleeve
5. **Shipping** — dropdown: Local pickup, Standard shipping, Rush (3-day)
6. **Email** — for delivery of the quote

Each field is required. No free-text "tell me about your project" box — that's what ate my time before.

## The Pricing Logic

I keep a Google Sheet with my actual costs. Columns:

- Product base cost per unit (at quantity breaks: 1-24, 25-49, 50-99, 100+)
- Decoration cost per unit per color per location
- Rush surcharge (flat 25% on decoration)
- Shipping estimate (flat $8 standard, $18 rush, $0 local)

The form responses flow into the sheet via Zapier. A formula column calculates the total, then a second formula builds a quote email body from a template:

> "Hi [Name], thanks for asking. For [quantity] [product] with [decoration] at [locations], your total is $[total] ($[unit price] per piece). Shipping: $[shipping]. Turnaround: [X] business days. Reply to this email to confirm and I'll send an invoice."

Zapier sends that email automatically. Total time per quote now: zero. I just review the inbox.

## What Changed

- **Response time**: from hours (sometimes a day) to under two minutes
- **Quote-to-order conversion**: went from roughly 18% to 31% — faster quotes catch people while they're still deciding
- **Time spent quoting**: about 6 hours a week down to roughly 20 minutes of review

## The Honest Trade-Off

Automation works when the inputs are predictable. The moment someone asks for something off-script — a custom dye sublimation panel on a non-standard garment, a rush order that needs a vendor I don't normally use, a 4XL+ sizing run — the form can't handle it and the quote has to be built by hand. I keep a separate intake form for "custom projects" that just collects details and routes to me personally. About 15% of requests go that route, and those are the ones that actually need a human.

If I hadn't split it that way, I'd have either forced weird orders into a rigid template (wrong pricing, angry customers) or spent the same time as before babysitting exceptions. The split is the part that actually made it work.
