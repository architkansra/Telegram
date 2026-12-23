# Automation merch quote

# How I Automated Merch Quotes and Stopped Losing Two Hours a Day

I run a small merch shop on the side, and for the first year the thing that ate my time wasn't printing or shipping — it was quoting. A customer would DM asking "how much for 24 hoodies with my logo?" and I'd open three supplier tabs, copy sizes, check tiered pricing, add shipping, and type it all back into a message. Forty-five minutes, sometimes twice a day.

I fixed it with a Google Sheet, a form, and one automation. Here's the exact setup.

## The pieces

- **Google Forms** for intake (free, mobile-friendly)
- **Google Sheets** as the pricing engine (formula-driven, version-controlled)
- **Make.com** (free tier) to route the submission to a quote template
- **Gmail** to send the final PDF

Total cost: $0/month. Setup time: one Saturday.

## Step 1: Build the pricing sheet

I created one sheet with three tabs:

1. **Products** — SKU, base cost, print method, setup fee, turnaround days
2. **Tiers** — quantity brackets (1–11, 12–24, 25–49, 50+) with per-unit price
3. **Shipping** — flat rates by zone

The quote cell is a single formula:

```
=VLOOKUP(qty, Tiers!$A:$C, 3, TRUE) * qty + VLOOKUP(sku, Products!$A:$D, 4, FALSE) + VLOOKUP(zone, Shipping!$A:$B, 2, FALSE)
```

That returns a total. I added a 35% margin column next to it so I see both cost and retail price.

## Step 2: The intake form

Fields: name, email, product type (dropdown), quantity, print location (front/back/sleeve), ship-to zip, deadline.

The dropdown maps directly to SKU codes in the sheet. No free text for product names — that's what broke my old manual quoting.

## Step 3: The automation

In Make, one scenario: Form submission → add row to Sheet → wait for formula calc → pull the computed retail price → fill a Google Doc template → convert to PDF → email to customer + CC me.

The template has merge fields: `{{name}}`, `{{product}}`, `{{qty}}`, `{{total}}`, `{{turnaround}}`. It looks like a real quote, not a spreadsheet dump.

## The honest limitation

This works because my catalog is small — around 40 SKUs. If you sell thousands of variants or need live supplier API pricing, the sheet approach collapses fast. I tried adding a supplier price feed once; it kept breaking when they changed column headers. At that scale, you need a real CPQ tool, not a spreadsheet.

## The result

Quote turnaround went from 45 minutes to under 3 minutes (most of that is me glancing at the email before sending). I now quote 6–8 requests a day instead of 2, and I've never undercharged since the margin formula is locked.

If you want my exact sheet template, the link is in my bio — duplicate it and swap in your own costs. Don't forget to test the VLOOKUP with a quantity of 1 before you trust it.
