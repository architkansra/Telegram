# Automation merch quote

# How I Automated Merch Quotes for My Shop

I sell custom merch — shirts, mugs, stickers — and for the first two years of my shop, every quote was manual. A customer DMs me, I message my supplier, wait a day, relay the price, customer goes quiet, repeat. I was spending roughly six hours a week just on quoting, and I was losing orders because I was slow.

Last spring I rebuilt the whole thing as an automated flow. Here's exactly what I built, what it cost, and where it still breaks.

## The Before

My old process looked like this:

1. Customer fills out a Google Form with product, quantity, colors, shipping country.
2. I read the email notification.
3. I open my supplier's portal, enter the specs, get a quote.
4. I reply to the customer with price + turnaround.
5. They approve or disappear.

Steps 2–4 were the killer. I could only do them in batches, usually evenings, so a form submitted at 9 AM got a reply at 9 PM. By then half the customers had moved on.

## The Build

I now run everything through Make.com (formerly Integromat). Total build time was about four hours spread over a weekend. Monthly cost: $9 for Make's starter plan plus $0 for everything else since I already had the accounts.

**Trigger:** Google Form submission (via Google Sheets row added).

**Step 1 — Parse the request.** I use a Text Parser module to extract product type, quantity, color count, and destination country from the form fields. Nothing fancy, just regex on known fields.

**Step 2 — Route to supplier API.** I have three suppliers I rotate between. Each has a slightly different API, so I built three parallel branches in Make, each one a "Get quote" HTTP module. Only the branch matching the product type runs — shirts go to Supplier A, mugs to Supplier B, stickers to Supplier C. Routing is done with a simple filter on the product field.

**Step 3 — Compare and pick cheapest.** For shirts I actually query two suppliers and use a Math module to pick the lower total landed cost including shipping. I store both in a Google Sheet called "Quote Log" with columns: timestamp, customer email, product, qty, chosen supplier, cost, margin applied, final quote, sent status.

**Step 4 — Apply markup.** I apply a flat 40% markup on cost, then round to the nearest dollar. For quantities over 100 I drop to 35% markup automatically via an If/Else module. This is the one business rule I hard-coded; everything else is data-driven.

**Step 5 — Send the quote email.** I use a Gmail module to send a templated email from my business address. Template includes product, qty, final price, turnaround estimate (I hard-code "10-14 business days" since that's stable), and a Stripe payment link generated in the next step.

**Step 6 — Generate payment link.** Stripe's API creates a one-time payment link for the exact quote amount. I append the link to the email template before sending.

**Step 7 — Log and notify.** Write the row to Quote Log, then send me a Slack message with customer name + quote total so I know something happened.

## What Changed

Quote turnaround dropped from hours to under two minutes. My conversion rate on quotes went from roughly 28% to 51% — I attribute most of that to speed, though I also suspect removing the "let me check and get back to you" friction mattered. I now spend about 40 minutes a week total on merch ops, mostly handling edge cases and rush orders.

## Where It Still Breaks

Honest limitation: the routing breaks when a customer wants a product I don't have a supplier branch for. I get maybe two or three of these per month — someone asking for embroidered caps or tote bags. The flow silently fails to send a quote, and the customer gets nothing. I catch these because my Slack notification doesn't fire, but I only check Slack twice a day, so there's a delay.

My current workaround is a catch-all branch that emails me directly when no supplier matches, so I can handle it manually. It's not automated, it's just a safety net. The real fix would be adding more suppliers and branches, but each new supplier means learning their API and maintaining another branch — I haven't justified that cost yet since edge cases are rare.

Another trade-off: the 40% markup is blunt. It works for standard shirts but undervalues complex multi-color prints where my time and setup costs are higher. I've considered adding a color-count multiplier but keep deferring it because the current numbers are "good enough" and I'd rather spend time on design.

## What I'd Tell Someone Starting

Don't automate the quoting logic first. Automate the *delivery* first — just getting the email out fast with a human still doing the math. That alone probably doubled my conversion. Then add the math. Then add the supplier comparison. Each layer took about an hour and each one I could test independently.

Also: log everything. My Quote Log sheet has saved me twice when a customer disputed a price — I had the exact timestamp and the supplier cost I based it on.

If you're on Shopify, there are apps that do most of this natively. I'm not, so Make.com was the cheaper path. Pick whichever costs less time, not less money.
