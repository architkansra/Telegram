# Automation merch quote

# I Stopped Quoting Merch Manually and Cut My Response Time to Under Two Minutes

Last quarter I realized I was spending roughly ninety minutes a day answering the same question: "How much for 50 shirts with a two-color front and back print?" I run a small print-on-demand shop that handles custom apparel, mugs, and tote bags for local businesses and online sellers. Quoting was the bottleneck, not production.

I automated the quote process. Here is exactly how I did it, what it costs, and the one trade-off I still live with.

## The Problem With Manual Quoting

Every quote used to require the same checklist:

- Ask for garment style, color, and quantity
- Ask for print locations and color count
- Calculate blank cost plus print cost plus markup
- Add shipping estimate
- Email back a PDF or reply in DMs

At 4-6 quotes a day, that was over an hour of typing the same math. Worse, half the quotes came in while I was away from my desk, so replies sat for hours and buyers went elsewhere.

## The Stack I Landed On

I did not build this from scratch. I stitched together tools I already paid for:

- **Google Forms** for the intake (free, mobile-friendly)
- **Google Sheets** as the rate card and quote log (free)
- **Make (formerly Integromat)** as the connector (about $9/month on the Core plan)
- **PandaDoc** for the actual quote PDF with e-signature ($19/month)
- **Stripe** for deposits (2.9% + 30¢ per transaction)

Total fixed cost: roughly $28/month plus per-transaction fees. That replaced a virtual assistant I was paying $250/month for part-time quoting help.

## How the Flow Works

1. A buyer fills out the Google Form: garment, quantity, print locations, colors, ship-to ZIP.
2. Make watches the form responses. On a new row, it matches the garment to my supplier rate card in Sheets and pulls unit cost.
3. Make calculates: blank cost × quantity, plus print surcharge per location and color, plus a 40% margin, plus shipping via a USPS rate lookup.
4. Make sends the total and buyer email to PandaDoc, which generates a branded quote PDF with a "Pay deposit" button.
5. The buyer clicks, pays 50% via Stripe, and Make emails me a Slack ping with the order details and a production checklist.

From form submit to quote in inbox: under two minutes. I have timed it repeatedly.

## Three Details That Made It Actually Work

**Quantity breaks are explicit.** My sheet has columns for 1-24, 25-49, 50-99, 100-249, 250+. Make uses a lookup with the quantity as the key. No more mental math on whether 48 shirts rounds down to the 25 tier.

**Print location fees are stacked, not multiplied.** A two-location, two-color print is not 2×2. It is front (base) + back (add-on) + second color (add-on). I wrote the formula once and locked the cells. This single fix eliminated the most common error I used to make by hand.

**The form asks for a deadline.** If the buyer needs rush, Make adds a 25% rush surcharge and flags the row red in my production sheet. I stopped forgetting rush jobs the week after I added this.

## The Honest Limitation

This system quotes standard orders well. It breaks on three things, and I handle them manually:

- **Mixed garments in one order** (say 24 hoodies and 30 tees). The form assumes one garment type. I have a "complex order" checkbox that routes to me instead of auto-quoting. About 15% of orders hit this path.
- **Custom placements** like sleeve prints or neck tags. My rate card covers front, back, and pocket only. Anything else, I quote by hand.
- **International shipping**. My USPS lookup is domestic. Anything outside the US, I quote manually and usually add two business days.

I also still personally review every quote over $500 before it goes out. That takes about two minutes and has caught two pricing errors in the last six months where a supplier had raised blank costs and I had not updated my sheet yet.

## What Changed

Before: roughly 90 minutes/day quoting, 24-hour average reply time, about 60% of quotes converted.

After: about 10 minutes/day on the complex orders, under two-minute reply time, conversion up to roughly 78%. I attribute most of that jump to speed, not price. Buyers who get a quote while they are still in buying mode actually read it.

If you want to copy this, start with the form and the sheet. Do not buy PandaDoc or Make until you have quoted at least twenty orders manually and know your real rate tiers. The automation only works as well as the pricing logic underneath it.
