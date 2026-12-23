# Automation merch quote

# How I Automated My Merch Quote Process (And Cut Hours of Back-and-Forth)

I run a small custom merchandise operation. T-shirts, mugs, tote bags, the usual. For the first year, every single quote was manual: customer emails me an idea, I price out blank cost, printing method, quantity tiers, shipping, and send back a number. The cycle was slow, inconsistent, and honestly exhausting.

Here's how I automated it and what actually worked.

## The Problem With Manual Quoting

My average quote took 12-15 minutes to build. Most of that was re-entering the same inputs: blank cost, print method (DTG, screen print, sublimation), number of colors, quantity, packaging, shipping. I was also inconsistent — sometimes I'd forget to add the 15% buffer I charge for rush turnaround, sometimes I'd underprice a low-quantity order because the per-unit blank cost was higher.

I was losing money on small orders and losing time on all of them.

## What I Automated First

I started with a Google Sheet. Not fancy, but it worked. Columns for: product type, blank cost (pulled from supplier price list), print method, colors, quantity, setup fee, packaging cost, shipping estimate, buffer percentage. One formula per row calculating total cost, per-unit cost, and suggested retail.

Then I layered in a simple web form using a free form builder that piped responses into the sheet via an integration. Customer fills out: product, quantity, colors, shipping zip. Sheet calculates quote. I review and send.

That alone cut my per-quote time from 12 minutes to about 3 minutes — mostly me reading and sending.

## The Tier Logic That Made It Accurate

The trick was encoding quantity tiers properly. My blanks cost more per unit at low quantities, so I built tiered lookup tables:

- 1-12 units: blank cost × 1.35 (no bulk discount)
- 13-49 units: blank cost × 1.15
- 50-99 units: blank cost × 1.05
- 100+: blank cost × 1.00

Then print method costs: DTG is $4.50 flat per print, screen print is $2.50 per print but with a $35 setup fee, sublimation is $3.75 per print with no setup. These numbers are baked into formula columns.

Shipping: I use flat rates by zip zone, estimated from my carrier's published rate table. Not perfect, but close enough that I'm not eating shipping costs.

## The Buffer Problem

I added a buffer column defaulting to 10%. For rush orders (under 5 business days), I manually change it to 15%. That's the one step I didn't automate because rush status isn't something customers reliably self-report accurately — they'll say "not urgent" and then email asking for it faster.

## Honest Limitation

The system is only as good as my supplier price list. When blank costs change (and they do, seasonally), I have to update the sheet manually. I've missed updates twice and quoted below cost. The fix I'm considering: a monthly reminder to re-verify supplier pricing, plus a sanity-check column that flags any quote where per-unit cost is below my floor price.

## Results

- Quote turnaround: from 24-hour average to under 10 minutes
- Consistency: every quote now includes buffer, packaging, and shipping
- Small orders: no longer losing money because the tiered blank cost catches the margin

If you're quoting merch manually and feeling the drag, start with a spreadsheet and tiered lookups. You don't need software — you need consistent math.
