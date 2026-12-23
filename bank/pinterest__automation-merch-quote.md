# Automation merch quote

# How I Automated Merch Quote Responses and Stopped Losing Orders

Three months of watching custom merch inquiries die in my inbox pushed me to build a quote automation that now handles 80% of requests without me touching them.

The problem was simple: a customer emails "how much for 50 embroidered hoodies," I'm asleep or printing, the thread sits for six hours, and they've already ordered from someone else. I was losing roughly one in four inquiries to response delay alone.

## What I built

The system has four pieces. Total build time was about 14 hours over a weekend, and I'll break down the cost at the end.

**1. Intake form (free)**
I replaced my "email us" button with a Tally form embedded on the site. Fields: product type, quantity, decoration method (embroidery, screen print, DTF), garment color, deadline, and contact info. Five required fields, one optional notes field. Completion rate is 71% — the old email method converted at maybe 40% because people didn't know what to include.

**2. Quote engine (Make.com + Google Sheets)**
The form feeds a Make scenario that looks up base cost from a pricing sheet. My sheet has rows for product, decoration type, quantity tier, and unit price. The scenario matches the closest tier at or above the requested quantity — so 47 hoodies quotes at the 50-unit price, which protects margin on small runs.

**3. Pricing logic**
I charge a 35% markup over blank + decoration cost. Setup fees are $25 for screen print (per color), $0 for embroidery, $15 for DTF transfers under 24 units. Shipping is calculated at $0.85 per unit with a $12 minimum. Rush fee is 20% if delivery under 7 business days.

The scenario multiplies: (unit cost × 1.35) × quantity + setup fees + shipping + rush (if applicable). Output is a PDF via DocuSign template — actually, I use a simpler route: Make generates a Google Doc from a template and exports PDF, then emails it.

**4. Follow-up sequence**
If no reply in 48 hours, an automated follow-up sends: "Here's your quote again, plus 5% off if ordered by Friday." I tested 5% vs 10% — 5% recovered 22% of stalled quotes, 10% recovered 24%. Not worth the margin hit, so I stayed at 5%.

## The numbers after 60 days

- Quote response time: from ~6 hours to under 4 minutes
- Inquiry-to-quote conversion: 40% → 71%
- Quote-to-order conversion: 18% → 26%
- Time saved: roughly 6 hours per week previously spent typing quotes

## The honest limitation

The system breaks on custom artwork. If someone wants a logo digitized for embroidery, or needs a mockup with specific Pantone matching, the quote comes out wrong and I have to manually revise. About 15% of inquiries fall into this category. I handle those by routing them to a separate "complex quote" path that notifies me to call the customer directly.

Also, the pricing sheet requires monthly maintenance. Blank garment costs fluctuate — I update the supplier price column every first Monday and the scenario pulls fresh numbers automatically. Skipping an update once cost me $340 in underpriced orders.

## What I'd tell someone starting

Don't automate the quoting until you've manually quoted at least 100 orders. You need to know your real costs, your actual time per quote, and where customers get confused. My first attempt automated too early and quoted a 200-unit order at unit pricing that should have been tiered — lost $180 on that single order before I caught the logic error.

Start with the intake form. Even without automation, it alone raised my conversion rate because customers arrived with complete specs instead of "how much for shirts?"
