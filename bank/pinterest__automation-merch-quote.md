# Automation merch quote

# Automating Merch Quotes: How I Stopped Losing Hours to Manual Estimates

I run a small custom merch shop — shirts, hoodies, tote bags, the usual. For the first year, every quote was a manual spreadsheet exercise. A customer would email "50 hoodies, 3 colors, embroidery on chest," and I'd open four supplier tabs, check blank costs at different quantity breaks, factor in print setup fees, add margin, and type it all back into an email. Forty-five minutes per quote, sometimes more. Half the time the customer had already gone elsewhere.

So I built an automation. Here's exactly what it does, what it cost me, and where it still breaks.

## The Stack

I didn't buy a SaaS quoting tool. I tried three and none fit merch well because margin rules for blanks differ from decoration, and decoration depends on stitch count or print area. Instead I wired together:

- **Airtable** as the quote database (free tier, then $20/mo)
- **Zapier** to catch form submissions and trigger actions ($29/mo, Starter plan)
- **A custom Python script** on a $5/mo DigitalOcean droplet that calculates blank + decoration + shipping + margin
- **SendGrid** for the outgoing quote email ($19/mo for 50k emails)

Total: about $73/mo. I recovered that in the first week from two quotes I would have missed.

## How a Quote Flows Now

1. Customer fills a form on my site: product type, quantity, decoration method, artwork file link, zip code.
2. Zapier catches the submission and POSTs the JSON to my droplet endpoint.
3. Python pulls the current blank cost from a cached supplier CSV (refreshed nightly via cron), calculates decoration cost based on method (embroidery uses stitch-count tiers; screen print uses color count × quantity breaks), applies my margin rules, adds estimated shipping from a zone table, and returns a quote object.
4. Zapier writes the result into Airtable as a new record with status "Draft."
5. A second Zap sends the formatted email via SendGrid with a "reply to accept" link.

The whole thing runs in about 8 seconds. I get a Slack ping with the quote summary. If the customer replies "accept," another Zap flips the Airtable status to "Approved" and creates a production ticket.

## The Margin Rules (The Part That Took Longest)

This is where most generic tools fail. My rules:

- Blanks: cost + 40% markup
- Decoration: cost + 55% markup (higher because of setup labor)
- Orders under $200: flat $15 handling fee
- Orders over $1,000: 5% discount on total
- Rush (under 5 business days): +25%

Encoding these as nested if-statements in Python took an afternoon. The tricky part was embroidery, where stitch count scales non-linearly. I built a tier table: 0–5k stitches, 5k–10k, 10k+. Each tier has a base fee plus per-1k increments. That alone cut quote variance by about 12% compared to my old gut estimates.

## What Broke (And Still Breaks)

Supplier pricing changes. My nightly CSV refresh catches most of it, but one supplier updated their site layout and my scraper silently returned cached stale prices for 11 days before I noticed. I now have a sanity check: if blank cost for any item shifts more than 15% day-over-day, the script flags it and holds the quote for manual review instead of sending. That's saved me twice.

Artwork is the other weak point. If a customer uploads a 72dpi JPEG for a 12-inch screen print, the quote goes out fine, but production comes back impossible. I added a form field asking for dimensions and DPI, and the script warns (but doesn't block) when inputs look wrong. Blocking would lose orders; warning keeps me in the loop.

## Honest Trade-Off

The system is great for standard orders. It's mediocre for anything custom-shaped: all-over print, cut-and-sew, or items from suppliers without structured pricing pages. For those, I still quote manually — maybe 3–4 times a month. I considered building a more flexible rules engine, but the maintenance cost would exceed the time saved. The 80/20 rule holds here: automating the common cases bought back roughly 6 hours a week, which I now spend on sourcing new products instead of typing numbers.

## Results After Six Months

- Quote turnaround: 45 minutes → under 10 seconds
- Quote volume I can handle: ~4/day before → ~15/day now
- Conversion rate on quotes: 22% → 31% (I attribute this to speed — customers quote-shop, and being first matters)
- Margin accuracy: within 3% of final invoice on 94% of orders

If you're quoting merch manually and it's eating your week, start with just the Airtable + form + email piece. You don't need the Python layer until the volume justifies it. But if you do build it, put the sanity checks in from day one — silent stale pricing is worse than no automation at all.
