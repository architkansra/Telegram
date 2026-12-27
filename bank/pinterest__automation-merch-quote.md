# Automation merch quote

# Automating Merch Quotes: How I Cut Quote Time From 20 Minutes to 30 Seconds

I run a small custom merchandise operation on the side — mostly tote bags, mugs, and T-shirts for local events and small brands. For the first year I quoted every order by hand. A customer would email saying "I want 50 blue tote bags with a one-color print, can you send a price?" and I'd open my spreadsheet, look up blank cost, look up print cost, calculate per-unit, apply quantity tier, add shipping estimate, type it into an email, and send. That took 15-20 minutes per quote. I was losing time I could have spent actually producing orders.

I automated it. Here's the exact setup.

## The Problem With Manual Quoting

The math isn't hard. It's just tedious and repetitive, and the inputs are always the same four things:

1. **Product type** (tote, mug, tee, hoodie)
2. **Blank cost** per unit at the quantity tier
3. **Print cost** — one-color, two-color, full-color, front only, front and back
4. **Quantity**

Shipping is a flat estimate based on quantity bracket. There's nothing creative about any of this. It's arithmetic with a lookup table.

The real cost of manual quoting wasn't the time — it was the inconsistency. I'd forget to apply a tier, or misread my spreadsheet, or quote the wrong print color count. I once underquoted a 100-unit order by $140 because I used the 50-unit blank price. That mistake came out of my pocket.

## What I Built

I built a simple quoting tool using **Google Sheets + Google Apps Script + a basic HTML form**. Total cost: $0. Total time to build: about 4 hours on a Saturday.

### The Lookup Table (Sheet 1)

One tab called "Pricing" with these columns:

| Product | Quantity Min | Quantity Max | Blank Cost | One-Color | Two-Color | Full-Color |
|---------|-------------|-------------|-----------|-----------|-----------|-----------|
| Tote    | 1           | 24          | $4.20     | $2.50     | $3.75     | $5.00     |
| Tote    | 25          | 49          | $3.80     | $2.25     | $3.40     | $4.50     |
| Tote    | 50          | 99          | $3.40     | $2.00     | $3.00     | $4.00     |
| Tote    | 100         | 249         | $3.00     | $1.75     | $2.60     | $3.50     |

That's the whole engine. The Apps Script does a lookup on product + quantity range + color count, multiplies by quantity, adds shipping bracket, and returns a total.

### The Form (Sheet 2)

A simple HTML form hosted via Apps Script Web App. Customer picks:
- Product type (dropdown)
- Quantity (number input)
- Print colors (dropdown: 1, 2, full color)
- Print location (front only / front + back)
- Shipping (local pickup / ship to address)

They hit "Get Quote" and get an instant price breakdown:

```
Tote Bags — 50 units
Blank cost: $3.40 × 50 = $170.00
One-color print (front): $2.00 × 50 = $100.00
Subtotal: $270.00
Shipping (50-99 units): $18.00
TOTAL: $288.00
```

I also added a "Request Order" button that pre-fills an email to me with the quote details so the customer can just hit send.

## The Numbers After 6 Months

- **Quote time**: from ~18 minutes average to ~30 seconds (just reviewing the auto-generated email before sending)
- **Quote volume**: went from ~12 quotes/week to ~28 quotes/week (customers self-serve now, I just approve)
- **Error rate**: zero underquotes since launch. The formula doesn't make arithmetic mistakes.
- **Conversion rate**: rough estimate, went from about 40% of quotes becoming orders to about 55%. I think instant pricing reduces the back-and-forth delay where customers lose interest.

## One Honest Limitation

The tool can't handle complex custom requests — things like "I want 30 tote bags with a one-color print on the front and a full-color photo on the back, plus a custom interior label." Those still need a manual quote. About 15-20% of my requests fall into this category. I handle those the old way, but the volume is low enough now that it doesn't eat my time.

Also, I have to update the pricing tab when my supplier changes blank costs or when I renegotiate print rates. That's a 10-minute task every few months, not a daily burden.

## If You Want to Build This

You don't need to know how to code beyond basic JavaScript. Google Apps Script has good documentation and there are templates for spreadsheet-backed web apps. The key is spending time on the pricing table first — get your tiers right, get your print costs accurate, and the automation part is straightforward.

Start with just the spreadsheet and a VLOOKUP formula. You can build the web form later. Even the spreadsheet alone cut my quote time in half because I stopped doing mental math across multiple tabs.
