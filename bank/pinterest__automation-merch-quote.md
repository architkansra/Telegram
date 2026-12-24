# Automation merch quote

# How I Automated My Merch Quote Process (And Cut Response Time From 4 Hours to 4 Minutes)

I run a small custom merch shop. For the first two years, every quote request landed in my inbox as a messy email: "Hi, how much for 50 shirts with our logo, maybe hats too?" I'd open a spreadsheet, look up blank costs, add decoration, estimate shipping, type it up, send it back. Average turnaround: about four hours. By then, half the leads had already moved on.

I built an automated quoting flow that now handles 80% of requests without me touching them. Here's exactly how.

## The Stack

- **Form:** Typeform (free tier, then $25/month once I needed conditional logic)
- **Automation:** Make.com (formerly Integromat), $9/month
- **Pricing logic:** Google Sheets with a lookup table
- **Output:** PDF via Documint, emailed through Gmail
- **CRM:** Notion database (free)

Total monthly cost: roughly $34. It pays for itself on the first order it captures that I would've lost to slow response time.

## The Quote Logic

The core of the system is a pricing sheet with these columns:

| Blank Item | Base Cost (qty 1-24) | Base Cost (qty 25-99) | Base Cost (qty 100+) | Decoration Type | Decoration Cost Per Unit | Setup Fee |
|---|---|---|---|---|---|---|

I built a lookup using `VLOOKUP` on item + quantity tier. The Make scenario triggers on a new Typeform response, reads the sheet, calculates:

- Base cost × quantity
- Decoration cost × quantity
- Setup fee (one-time, waived above 100 units)
- Shipping estimate (flat rate by zone, looked up from a second sheet)
- 12% markup
- Round to nearest $0.50

The final number gets written to a Documint template that pulls in the customer's name, item description, quantity, and a line-item breakdown.

## The Form Design

This mattered more than I expected. My first version had 14 fields and a 40% abandonment rate. I cut it to 6:

1. Name + email
2. What items (multi-select: tees, hats, mugs, totes)
3. Quantity range (dropdown: 1-24, 25-99, 100-249, 250+)
4. Decoration type (dropdown: screen print, embroidery, DTG, none)
5. Upload logo (file upload)
6. Deadline (dropdown: rush 3-5 days, standard 10-14 days, flexible)

The quantity ranges map directly to my cost tiers, so there's no manual tier selection. The deadline field adds a rush surcharge automatically: 25% for rush.

## The Edge Cases I Had to Handle

**Multi-item orders.** Someone wants 50 tees AND 25 hats. The Make scenario loops through each selected item, calculates separately, then sums into one quote. This took me three attempts to get right because I was nesting arrays incorrectly.

**Logo complexity.** I can't auto-price digitizing or screen setup complexity. So the form asks "How many colors in your logo?" with options 1-2, 3-4, 5+. That maps to setup fees. It's not perfect, but it's close enough that I only adjust about 15% of quotes manually.

**Shipping.** I use flat rates by zone (Zone 1: $8, Zone 2: $12, Zone 3: $18). International quotes get flagged for manual review. I added a checkbox: "Shipping outside the US?" — if yes, the quote goes to a draft folder in Notion instead of auto-sending, and I get a Slack notification.

## What Actually Happened After Launch

First month: 34 automated quotes sent. 11 converted to orders. Previously, I was converting about 4 out of every 15 manual quotes, mostly because I was slow. The faster response time alone changed the math.

Second month: I added a follow-up sequence. If no reply in 48 hours, Make sends a "Did you have questions about your quote?" email. That added 3 more conversions.

Third month: I started tracking which items quoted most often. Tote bags were 40% of quotes but only 10% of orders. I raised the minimum order on totes from 25 to 50. Conversions on totes improved because the price dropped at higher volume, and I stopped wasting time on small tote runs.

## The Honest Limitation

The system breaks down on custom or unusual requests. Someone wants 30 shirts in 6 different sizes with name personalization on the back? That's a manual quote. The form can't handle variable data or complex size breakdowns. About 20% of requests still land in my inbox for manual handling, and honestly, those are often the highest-value orders, so I'm not complaining. I've thought about adding a "complex order" checkbox that routes to me directly, but I haven't built it yet. If you're reading this and you build it, send me a message.

## What I'd Do Differently

I'd start with the pricing sheet before touching any automation tool. I spent two weeks building Make scenarios before I realized my cost data was messy. Clean data first, automation second. Also, I'd test the quote output against 20 real past orders before going live. I caught a math error in the markup calculation (I was applying it to shipping, which I shouldn't have) during testing. That would've cost me money on every order.

If you're running a small merch business and still quoting by hand, this is the highest-ROI project I've done. The setup took about 12 hours spread over a weekend. Start with the spreadsheet.
