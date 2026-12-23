# Automation merch quote

# How I Automated Merch Quotes and Cut 4 Hours a Week

I run a small print-on-demand shop, and the part I hated most wasn't designing—it was chasing quotes. Every new product idea meant emailing three suppliers, waiting two days, and manually typing numbers into a spreadsheet. Last quarter I finally automated that whole loop, and now a quote that used to take 15 minutes happens in under 30 seconds.

Here's the exact setup, with the tools and numbers that mattered.

## The Old Way (and Why It Broke)

My old process looked like this:

1. Sketch or mockup a design
2. Email Supplier A, B, and C with quantity tiers (50 / 100 / 250 / 500)
3. Wait 24–72 hours
4. Copy prices into a Google Sheet with formulas for landed cost + shipping + margin
5. Pick the winner, save the quote PDF

That was fine at 5 products a month. At 40 products a month, I was spending about 4 hours a week just on step 2–4. Worse, quotes expired after 14 days, so half the spreadsheet was stale before I ever used it.

## The Stack I Built

I didn't buy an enterprise procurement tool. I stitched together four things I already paid for:

- **Zapier** (free tier + one paid task step) to move data between forms and sheets
- **Google Sheets** as the quote database and cost calculator
- **Tally** for a public-facing quote request form embedded on my site
- **Gmail + a filter** to catch supplier replies and route them to the right row

Total new cost: about $12/month for the Zapier paid step. Everything else was already on free plans.

## Step 1: One Form, One Row

I built a Tally form with these fields:

- Product type (dropdown: tee, hoodie, mug, tote, sticker sheet)
- Quantity tier (50 / 100 / 250 / 500 / 1000)
- Print method (DTG, screen print, sublimation, embroidery)
- Number of colors
- Blank color
- Ship-to ZIP

Every submission creates a new row in Google Sheets via Zapier. The row includes a timestamp and a unique Quote ID like `Q-2024-0047` (I keep the year prefix for my own sorting—easy to drop if you prefer).

## Step 2: Auto-Routing to Suppliers

This is where most of the time savings came from. I keep a second tab in the sheet called **Supplier Matrix** with columns:

- Supplier name
- Email
- Product types they handle
- Minimum order
- Turnaround days
- Last verified price date

A second Zap reads the new quote row, looks up which suppliers match the product type AND meet the minimum, and sends each one an email using a Gmail template. The template pulls in the Quote ID, quantity, print method, and colors from the row. Suppliers just reply with a price.

I send to 2–3 suppliers max. More than that and replies get confusing; fewer and I have no leverage.

## Step 3: Capturing Replies Without Typing

When a supplier replies, Gmail auto-labels the email with the Quote ID (I have them put `Q-XXXX` in the subject—it's in the template). A Zap watches for that label and creates a new row in a **Quotes Received** tab with: supplier, price per unit, setup fee, shipping, and turnaround.

I still manually verify the numbers once a week. The Zap gets me 90% there; supplier emails are messy enough that I don't trust full automation on the price field alone.

## Step 4: The Decision Sheet

My main sheet has a formula block that, for each Quote ID, pulls the lowest landed cost per unit (price + setup amortized + shipping / qty) and flags the winner. It also calculates my retail margin at three price points (low/mid/high) so I can see instantly whether a product is worth listing.

Landed cost formula I use:

```
= (unit_price * qty + setup_fee + shipping) / qty
```

Then margin:

```
= (retail_price - landed_cost) / retail_price
```

Simple. Nothing fancy. But having it auto-populate from the supplier replies cut my "is this worth it?" decision from 10 minutes to about 90 seconds.

## The Honest Limitation

The weak link is supplier reply format. About 30% of suppliers reply with a price embedded in a paragraph ("Hi, for 100 tees in 2 colors DTG we'd be around $8.50 each plus $35 setup…") instead of a clean number. My Zap can't parse those reliably, so I still hand-enter roughly one in three quotes. I tried training a regex parser and gave up—it broke on every supplier who changed their email signature. If you go this route, build the manual fallback in from day one rather than pretending full automation is coming.

## Results After 90 Days

- Quote turnaround: 24–72 hours → under 1 hour (when suppliers reply fast; worst case still 24 hours)
- My time per quote: ~15 min → ~2 min
- Products quoted per month: 12 → 40+
- Stale-quote problem: gone, because every row has a "valid until" date calculated at +14 days

## Quick Start Checklist

1. Pick your form tool (Tally, Typeform, or Google Forms—all work)
2. Build the Supplier Matrix tab first; it's the brain of the whole thing
3. Wire up only ONE supplier end-to-end before adding more
4. Add the manual verification step—don't skip it
5. Set a 14-day expiry so stale quotes don't mislead you

If you already use Zapier and Google Sheets, you can have a working version of this in a weekend. The hardest part isn't the automation—it's getting suppliers to agree to a consistent reply format. I solved that by sending a one-line request at the bottom of every quote email: *"Please reply with unit price, setup fee, and shipping as separate lines."* Compliance went from ~40% to ~75
