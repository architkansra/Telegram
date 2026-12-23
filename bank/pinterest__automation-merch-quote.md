# Automation merch quote

# How I Automated Merch Quotes and Cut Response Time to Under 4 Minutes

I run a small custom merchandise shop. For the first two years, every quote was manual: a customer emails asking for 50 embroidered polos with a 3-color logo, I open a spreadsheet, look up thread costs, calculate stitch counts, factor in digitizing fees, add margin, type it back. Average turnaround: 26 minutes per quote. I was losing deals to competitors who replied faster.

I now generate quotes automatically. Here's the exact setup.

## The Stack

- **Typeform** for the intake form (customer-facing, $25/month plan)
- **Make.com** (formerly Integromat) for the automation glue ($16/month for 10,000 operations)
- **Google Sheets** as the pricing engine (free)
- **Gmail** for delivery (free)

Total monthly cost: $41. Previous time spent on quoting: roughly 14 hours per week. Now it's under 1 hour.

## The Intake Form

The Typeform collects exactly six fields. No more, no less. I learned this the hard way — early versions had 14 questions and completion rates were terrible.

1. Product type (dropdown: t-shirt, polo, hoodie, hat, tote)
2. Decoration method (dropdown: screen print, embroidery, DTF transfer, sublimation)
3. Quantity (number field, min 12)
4. Number of colors in design (1–6)
5. Print locations (single, front+back, sleeve, full wrap)
6. Email address

That's it. I don't ask for artwork upfront. I don't ask for Pantone codes. I don't ask for shipping zip. Those come later, after they've seen a price.

## The Pricing Engine in Google Sheets

This is where the real work lives. I built a lookup table with 147 rows covering every product-method-quantity combination I offer.

Columns:
- Product
- Method
- Qty tier (12–24, 25–49, 50–99, 100–249, 250+)
- Base unit cost
- Per-color surcharge
- Setup/fee line (digitizing for embroidery = $45 flat, screen setup = $25 per color)
- Margin multiplier (1.65 for standard, 1.45 for orders over 250 units)

The quote formula in a hidden sheet tab:

```
=ROUND((BaseCost * MarginMultiplier * Qty) + (PerColorSurcharge * ColorCount * Qty) + SetupFee, 2)
```

I also added a "rush" toggle column that applies a 1.35 multiplier if the customer selects expedited turnaround.

## The Make.com Scenario

Five modules, runs in about 3 seconds:

1. **Typeform Watch Responses** — triggers when a form is submitted
2. **Google Sheets Search Rows** — matches product + method + qty tier to the correct pricing row
3. **Google Sheets Get Cell** — pulls the calculated total from the formula cell
4. **Gmail Send Email** — sends a formatted quote to the customer and a copy to me
5. **Google Sheets Add Row** — logs the quote into a tracker with timestamp, product, quantity, quoted price, and status

The email template includes:
- Line-item breakdown (unit cost, decoration, setup fee, total)
- Estimated production time (standard: 10–14 business days; rush: 5–7)
- Link to upload artwork
- A 72-hour price hold notice

## What Actually Happened

Week one after launch, I sent 34 quotes. Average response time from form submission to inbox: 3 minutes 40 seconds. Three customers replied within an hour — all three converted. Previously, my average conversion from quote to order was about 22%. In the first month post-automation it was 38%.

The bigger win wasn't speed. It was consistency. Before, I'd sometimes forget the digitizing fee on embroidery orders. Sometimes I'd use last month's thread pricing. The sheet doesn't forget.

## The Honest Limitation

This system quotes based on quantity tiers and color counts. It does not handle complex artwork — things like halftone separations, puff ink, or specialty threads. About 15% of requests fall outside the standard matrix and still need manual review. When that happens, Make.com routes the submission to a separate sheet tab flagged "manual review" and sends me a Slack notification (via a sixth module I added later). I quote those by hand, usually within a few hours.

The other problem: customers sometimes select "embroidery" when they actually want a 12-color logo. The form has no artwork upload, so I can't validate complexity upfront. I've considered adding a conditional question in Typeform that asks "is your design more than 6 colors?" for embroidery, but haven't implemented it yet.

## Numbers After 90 Days

- Quotes generated: 287
- Auto-quoted (no manual intervention): 241
- Manual review: 46
- Average quote value: $847
- Conversion rate (auto-quoted): 38%
- Conversion rate (manually quoted): 29%
- Hours saved per week: roughly 12

The conversion rate difference between auto and manual surprised me. I think faster response time is the main driver, but I also suspect the clean line-item format builds more trust than my old paragraph-style emails.

## If You're Building This

Start with the spreadsheet, not the automation. Get your pricing matrix airtight before connecting anything. I spent three weeks testing the sheet with real past orders before going live. Every discrepancy I found was a formula error, not a Typeform or Make.com problem.

Also: set up a test mode. Make.com lets you run scenarios manually before activating them. I ran 20 test submissions through the full pipeline before turning on live intake. Caught a bug where the qty tier lookup was returning the wrong row for quantities between 50 and 99 — an off-by-one error in my MATCH formula.

One more thing I'd change: I'd add a "how did you hear about us" field to the form. I didn't, and now I can't attribute revenue to any specific channel. Small oversight, annoying to fix retroactively.
