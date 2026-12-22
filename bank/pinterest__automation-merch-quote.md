# Automation merch quote

# Automating Merchandise Quotes: How I Stopped Manually Pricing Every Order

Six months ago, I was spending roughly four hours a week quoting custom merchandise orders by hand. A customer would send me a spec sheet — 200 hoodies, embroidered, three colors, split sizes — and I'd open three supplier portals, punch in the details, convert units, add decoration costs, mark up, and send back a PDF. Multiply that by twelve to fifteen requests a week and it ate a third of my workday.

I'm a print-on-demand and promotional products seller. Quoting is the gatekeeper to every sale, and I was the bottleneck.

## What I Automated and Why

The core problem wasn't generating a number. It was that every quote depended on variables scattered across different sources: blank costs from supplier catalogs, decoration fees from my decorator, shipping estimates from carriers, and my own margin rules. None of those sources talked to each other.

I built a quoting automation using three tools: Google Sheets as the database, Zapier as the glue, and a simple web form (Typeform) as the customer-facing intake. Total cost: $39/month for Zapier's Starter plan plus $25 for Typeform. The Sheets and form logic were free.

## The Intake Form

The Typeform collects structured data instead of freeform emails. Fields:

- Product category (dropdown: apparel, drinkware, accessories, bags)
- Quantity (number)
- Decoration method (dropdown: screen print, embroidery, DTF, sublimation)
- Number of colors or stitch count (conditional field)
- Print locations (multi-select: front, back, sleeve, etc.)
- Ship-to ZIP code
- Turnaround urgency (standard or rush)

Structured input is the foundation. Freeform emails create parsing nightmares. By forcing choices, the data arrives clean and consistent.

## The Pricing Engine in Google Sheets

I maintain one master pricing sheet with tabs for each supplier and decoration type. The tab structure:

- **Blanks tab**: SKU, supplier, base cost at quantity tiers (1-24, 25-49, 50-99, 100+), weight, lead time
- **Decoration tab**: Method, setup fee, per-unit cost by color/stitch count
- **Shipping tab**: Carrier, weight-based zones, flat rates
- **Rules tab**: My markup percentages by category (apparel 45%, drinkware 40%, accessories 50%), rush multiplier (1.35x)

When a form submission arrives via Zapier, a new row populates with the raw answers. A formula layer on a "Quote Output" tab calculates:

1. Blank cost from the Blanks tab using INDEX/MATCH on SKU and quantity tier
2. Decoration cost from the Decoration tab
3. Shipping estimate from the Shipping tab using weight and ZIP zone
4. Subtotal, markup application, and final quoted price

The Zapier action then generates a PDF quote from a Google Doc template, fills in customer name, line items, price, and delivery estimate, and emails it automatically. The customer gets a quote in under two minutes instead of two days.

## Handling Edge Cases

Three situations break the automation and route to me for manual review:

- **Custom dye jobs or color matching**: These require supplier negotiation and can't be table-looked-up. The form has an "other" checkbox that flags the row.
- **Orders over 1,000 units**: At that volume, supplier pricing is negotiable, so the automated tier pricing would overquote. I handle these personally.
- **International shipping**: My shipping tab only covers domestic zones. International requests route to manual.

These flags trigger a Slack notification so I can intervene within a few hours.

## The Trade-Off I Accepted

The honest limitation: my automation quotes based on current supplier pricing, and supplier costs change. I update the pricing sheet monthly, but between updates, margin can drift. Last quarter, one blank supplier raised costs 8% mid-cycle. My quotes were 8% underpriced for three weeks before I caught it. I lost roughly $340 in margin on those orders.

The fix I'm implementing: a Zapier scheduled trigger that sends me a reminder every Monday to spot-check five random SKUs against live supplier pricing. It's not perfect, but it catches drift before it compounds.

## Results After Four Months

- Quote turnaround: from 24-48 hours to under 2 minutes
- Time spent quoting: from 4 hours/week to 30 minutes/week
- Quote-to-order conversion: up from roughly 22% to 34%. I attribute this to speed — customers shopping multiple suppliers often buy from whoever quotes first
- Average order value unchanged, which tells me the automation didn't suppress pricing

The system isn't flashy. It's a spreadsheet with some wiring. But it turned quoting from a revenue bottleneck into a passive conversion channel, and that's the kind of automation that actually pays.
