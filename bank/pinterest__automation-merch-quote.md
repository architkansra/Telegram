# Automation merch quote

# How I Automated Merch Quotes and Stopped Losing Orders

For the first two years of running a small print-on-demand side business, every custom order started the same way: a customer DM'd me with a design idea, I opened four browser tabs to compare suppliers, hand-keyed quantities and sizes into a spreadsheet, and replied with a price 6 to 48 hours later. By the time I responded, half of them had already moved on.

I rebuilt that entire flow into an automated quote system. It now costs me about $23/month, takes roughly 12 minutes per week to maintain, and replies to quote requests in under 90 seconds. This is exactly how I built it, what I'd do differently, and the one trade-off I still live with.

## The Old Flow That Was Bleeding Orders

Before the rebuild, my quote process looked like this:

1. Customer fills out a Google Form with design description, quantities, sizes, shirt color, and delivery deadline.
2. I get an email notification.
3. I manually pull base costs from three suppliers (Printify, a local screen printer, and a DTG vendor).
4. I calculate shipping, add my markup, and type up a reply.
5. I send the quote and hope they haven't already ordered elsewhere.

The bottleneck wasn't the math. It was the latency. Most customers requesting custom merch are impulse-driven or event-driven. They're buying for a bachelorette trip, a team uniform, or a launch drop. A 24-hour delay killed more deals than price ever did.

## The Tools I Actually Used

I didn't build a custom app. I chained together tools I already paid for:

- **Google Forms** (free) for intake
- **Google Sheets** (free) as the data backbone
- **Zapier** ($19.99/month on the Starter plan) for automation
- **Pricing lookup table** (a second tab in the same Sheet)
- **Gmail** for sending the quote via templated email
- **Calendly** (free tier) for a "book a call if custom" fallback

Total monthly cost: $19.99 for Zapier plus $3 for a domain email alias. That's it.

## Step 1: Standardize the Intake Form

The single biggest unlock was forcing structured input. My old form asked open-ended questions like "What do you want?" and I'd spend ten minutes decoding answers.

The new form has these exact fields:

- Full name
- Email
- Product type (dropdown: T-shirt, Hoodie, Tote, Mug, Sticker, Other)
- Quantity (dropdown: 1-5, 6-11, 12-24, 25-49, 50-99, 100+)
- Print method preference (dropdown: DTG, Screen print, Embroidery, Not sure)
- Number of print locations (dropdown: 1, 2, 3+)
- Deadline (dropdown: Under 1 week, 1-2 weeks, 2-4 weeks, Flexible)
- Design file upload (optional)
- Notes (free text)

The quantity brackets matter. I priced everything in tiers, so forcing customers into tiers eliminated 90% of pricing edge cases.

## Step 2: Build the Pricing Lookup Table

In the same Google Sheet, I added a tab called `pricing`. Columns:

`Product | Method | Qty Tier | Base Cost | Print Cost | Shipping Est | Lead Days`

I manually entered my supplier costs for every combination I realistically quote. For my business, that's about 6 product types × 3 print methods × 6 quantity tiers = 108 rows. It took one Saturday afternoon.

I also added a `markup` column with a flat 1.6× multiplier on (base + print + shipping). I tested 1.5×, 1.6×, and 1.7× on real quotes for a month. 1.6× landed closest to what I'd have quoted by hand while covering the occasional rush-order discount I throw in.

## Step 3: The Zapier Automation

This is where the quote actually gets generated. Three Zaps, in order:

**Zap 1 — Form submission to row:** Google Form response → append a row in `orders` tab with timestamp, all form fields, and a generated `Quote ID` (I use a simple formula: `=TEXT(TODAY(),"YYYYMMDD")&"-"&ROW()`).

**Zap 2 — Price lookup:** When a new row appears in `orders`, Zapier searches the `pricing` tab using a multi-column lookup (Product + Method + Qty Tier). It pulls Base Cost, Print Cost, Shipping Est, and Lead Days into the same row. If no match exists (say, someone picked "Other" for product), it flags the row with `NEEDS MANUAL REVIEW` and emails me.

**Zap 3 — Send quote email:** Using the populated row, Gmail sends a templated email. The template includes:

- Greeting with name
- Product, quantity, method summary
- Unit price and total price
- Estimated lead time
- A "Reply to confirm or ask questions" CTA
- A Calendly link for complex requests

The email goes out automatically. Total time from form submission to quote in inbox: 45 to 90 seconds.

## Step 4: The Manual Review Catch

About 15% of quotes still need human eyes. These are:

- "Other" product selections
- 100+ quantity (I want to negotiate)
- Requests with 3+ print locations
- Anything with a deadline under 1 week (rush pricing decision)

For those, Zap 2 flags the row and Zapier sends me a Slack message (free tier) with the row link. I quote those by hand, usually within a few hours. These are also my highest-margin orders, so the manual time is worth it.

## What I'd Do Differently

Two things:

**1. I'd add a "deposit to hold" link from day one.** I didn't include payment collection in v1. Customers would get a quote, say "sounds great," and then go quiet for a week. Adding a Stripe payment link for a 30% deposit in the quote email cut my quote-to-order time from days to hours. I added this in month three and it was the second-biggest improvement after latency itself.

**2. I'd price embroidery separately from the start.** Embroidery has thread-count variables that don't fit tiered pricing. I shoehorned it into the same table and had to redo it twice. If I rebuilt, I'd give embroidery its own lookup tab.

## The Honest Trade-Off

Here's the limitation I still live with: **the system can't handle
