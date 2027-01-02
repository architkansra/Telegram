# Automation merch quote

# How I Automated Merch Quote Requests (And Cut My Sourcing Time by 70%)

I sell custom apparel and accessories through a small online shop, and for years my biggest time sink wasn't designing—it was chasing quotes. Every new product meant emailing 4-6 suppliers, waiting 2-3 days for replies, comparing spreadsheets, and following up on the ones who ghosted. I was spending roughly 8-10 hours a week just on quote requests. That's when I built a simple automation that now handles the entire first round for me.

Here's the system I use today.

## The Problem With Manual Merch Quotes

When you source custom merchandise—t-shirts, mugs, hats, tote bags, stickers—you're not just comparing unit prices. You're comparing:

- MOQ (minimum order quantity) per SKU
- Setup/plate fees
- Shipping to your warehouse
- Turnaround time
- Available decoration methods (screen print, DTG, embroidery, sublimation)
- Color matching (Pantone vs. approximate)
- Reorder pricing vs. first-run pricing

A single product might have 3 variants × 4 suppliers × 2 decoration methods = 24 line items to compare. Doing that by hand is where the time disappears.

## My Automation Stack

I didn't build anything fancy. I used tools I already had:

- **Google Sheets** as the quote database (one tab per product category)
- **Zapier** to connect forms to sheets and send emails
- **Typeform** for intake (so suppliers get a clean, consistent RFQ)
- **Gmail templates** for follow-up sequences
- **Looker Studio** for a simple comparison dashboard

Total cost: about $35/month. Time to build: one weekend.

## Step 1: Standardize the RFQ

The biggest mistake I made early on was sending different information to different suppliers. One would get a photo, another would get dimensions, another would get a vague "about 500 units." That's why quotes came back incomparable.

I built a single RFQ template that includes everything a supplier needs to quote accurately:

```
Product: [name]
Blank/SKU: [if known, or "open to suggestion"]
Decoration method: [screen print / DTG / embroidery / sublimation / none]
Number of colors: [X]
Print locations: [chest, back, sleeve, etc.]
Quantities by size: [S: 50, M: 100, L: 100, XL: 50]
Target ship date: [date]
Ship to: [ZIP code]
Artwork available: [yes - attached / yes - on request / no]
Compliance needed: [OEKO-TEX / CPSIA / none]
```

I put this into a Typeform with conditional logic. If someone selects "embroidery," it asks stitch count. If they select "sublimation," it asks for all-over or spot. This means every supplier gets identical, complete information.

## Step 2: Supplier Database in Google Sheets

I maintain one master sheet called `Suppliers` with these columns:

- Supplier name
- Contact email
- Product categories they handle (comma-separated)
- Decoration methods offered
- Typical MOQ
- Typical turnaround (days)
- Shipping origin (US, overseas, etc.)
- Last quote date
- Average response rate (I track this manually)
- Notes

When I need quotes for a new product, I filter by category + decoration method. That gives me my target list in 10 seconds instead of 30 minutes of searching old emails.

## Step 3: The Zapier Workflow

Here's where the time savings actually happen.

**Zap 1: Form → Sheet + Email**

When a new RFQ is submitted via Typeform (either by me or a client), Zapier:
1. Adds a row to a `Quotes` sheet with all form data
2. Sends the formatted RFQ email to each supplier on the filtered list
3. Creates a follow-up task in my task manager for day 3

**Zap 2: Reply Detection → Sheet Update**

I use a Gmail filter that tags incoming supplier replies with `quote-reply`. Zapier watches that label, parses the email body for price patterns (I use a regex for dollar amounts + "per unit" or "each"), and logs the extracted price into the `Quotes` sheet under that supplier's column.

This isn't perfect—some suppliers reply with attachments or weird formatting—but it catches about 80% of replies automatically. The rest I paste in manually (takes ~2 minutes each).

**Zap 3: Follow-Up Sequence**

Day 3: If no reply logged, send a gentle nudge email ("Just checking this didn't get lost—happy to clarify anything").

Day 7: If still nothing, mark as "no response" and move on.

This alone recovered about 15% of quotes that would have silently died.

## Step 4: Comparison Dashboard

I built a simple Looker Studio dashboard that pulls from the `Quotes` sheet. It shows:

- Side-by-side price per unit at each quantity tier
- Total landed cost (unit price × qty + shipping + setup fees)
- Turnaround comparison
- A "best value" score I calculate as: `(unit price × 0.5) + (turnaround days × 0.3) + (shipping cost × 0.2)`

The weights are mine—I care most about unit price, then speed, then shipping. Someone with different priorities could adjust the formula.

## Results After 6 Months

- Quote request time: from 8-10 hrs/week to ~2 hrs/week
- Response rate from suppliers: up from ~60% to ~78% (standardized RFQs get taken more seriously)
- Average quote turnaround: down from 3.2 days to 1.9 days
- I now compare 5-6 suppliers per product instead of 2-3 (because it's easy)
- Caught 3 pricing errors where suppliers quoted wrong tiers—comparing in a dashboard makes outliers obvious

## The Honest Limitation

The automated email parsing (Zap 2) breaks more often than I'd like. Suppliers quote in tables, PDFs, forwarded threads, and reply-all chains. The regex catches clean replies but misses roughly 20% of them, especially anything with attachments. I still manually paste about 5-6 quotes per week. If I were doing this at higher volume (50+ RFQs/week), I'd need a proper parsing tool or a human VA. For my current volume (~1
