# Automation merch quote

# How I Automated Merch Quotes and Cut Turnaround From Days to Minutes

I run a small custom merchandise shop — mostly t-shirts, stickers, and mugs for local businesses and school groups. For years, quoting was my biggest time sink. A customer would email asking for "50 shirts, 2 colors, front and back print, what's the price?" and I'd spend 20 to 40 minutes per request: pulling blank costs, calculating print area, checking freight, adding margin, formatting a PDF. With 15 to 20 quote requests a week, that was nearly a full day of unpaid admin work.

I finally automated the entire flow. Here's exactly what I built, what it costs, and where it still breaks.

## The Problem With Manual Quoting

Manual quoting has three failure modes I kept hitting:

1. **Inconsistent pricing.** I'd forget a setup fee one week and charge it the next. Customers noticed.
2. **Slow response time.** By the time I replied, the buyer had already ordered from someone faster.
3. **No paper trail.** Quotes lived in email threads. Disputes about "you said X" were brutal.

I needed a system that took a customer's inputs, applied my actual cost structure, and returned a clean quote — fast, consistent, and logged.

## The Stack I Chose

I kept it deliberately simple and cheap:

- **Google Forms** for intake (free, everyone knows how to use it)
- **Google Sheets** as the calculation engine
- **Make.com** (formerly Integromat) to glue everything together ($9/month for 10,000 operations)
- **PDFMonkey** or **DocuSign templates** for formatted quote PDFs ($12/month)
- **Gmail** for delivery with a templated response

Total cost: about $25/month. Total build time: one weekend.

## Step 1: Intake Form

I created a Google Form with these fields:

- Customer name and email
- Product type (dropdown: t-shirt, sticker, mug, tote bag)
- Blank color (white, black, heather — affects base cost)
- Quantity (number)
- Print locations (checkboxes: front, back, sleeve, etc.)
- Number of colors (1, 2, 3+)
- Rush order? (yes/no, adds 25%)
- Delivery method (pickup, local ship, freight)

The key decision: I made quantity a single number, not a range. "50 to 100" is where humans create ambiguity. Force a single integer.

## Step 2: The Calculation Sheet

In Google Sheets, I built a pricing table with these columns:

| Product | Base Blank Cost | Print Cost Per Location | Setup Fee | Margin % |
|---|---|---|---|---|
| T-shirt (white) | $2.80 | $1.20 | $35.00 | 45% |
| T-shirt (black/heather) | $3.40 | $1.20 | $35.00 | 45% |
| Sticker (3") | $0.15 | $0.08 | $25.00 | 50% |
| Mug (11oz) | $3.20 | $1.50 | $20.00 | 40% |
| Tote bag | $2.40 | $1.30 | $30.00 | 45% |

Then a calculation tab takes the form responses and runs:

```
= (base_cost * quantity) + (print_cost * locations * quantity) + setup_fee
```

Then applies margin:

```
= subtotal * (1 + margin%)
```

Then adds freight from a lookup table by ZIP code zone (I pre-calculated 5 zones, $8 to $22). Rush multiplier applies last.

I also added a "minimum order" check: if the quoted total came in under $75, the sheet flagged it for manual review. My margin floor matters more than winning tiny jobs.

## Step 3: The Automation Flow in Make.com

Here's the exact scenario I built, module by module:

1. **Google Forms → Watch Responses** (trigger, polls every 5 minutes)
2. **Google Sheets → Search Rows** (look up pricing table row matching product + color)
3. **Google Sheets → Add Row** (log the quote request with timestamp and a unique Quote ID like Q-2024-0047)
4. **PDFMonkey → Create PDF** (pass variables: customer name, line items, totals, terms)
5. **Gmail → Send Email** (attach PDF, use template body)

The whole flow runs in under 90 seconds from form submission to inbox delivery.

I added one branch: if quantity > 500, route to a Slack notification instead of auto-quoting. Big orders get a human call — that's a deliberate business decision, not a technical limitation.

## Step 4: The Quote PDF Template

I built a clean one-page quote in PDFMonkey with:

- My logo and contact info
- Quote ID and date
- Line items with quantity, unit price, subtotal
- Freight line (shown separately so customers can see shipping isn't inflated)
- Total
- Terms: "Quote valid 30 days. 50% deposit to schedule. Balance due on delivery."

The terms line saved me from three disputes in the first month alone.

## What Went Wrong (and How I Fixed It)

**Issue 1: Color count broke the math.** My first version treated 1-color and 3-color the same. I had to add a "color tier" column (1-2 colors = standard rate, 3+ = +$0.40 per location). Took 20 minutes to fix the sheet formula.

**Issue 2: Customers wanted revisions.** The form didn't allow "change my quantity from 50 to 75." I added a "Revision of Quote ID" field. If filled, the flow skips the PDF and emails me a note to update the original. Ugly but functional.

**Issue 3: Freight zones were wrong.** My ZIP-to-zone lookup missed rural addresses, undercharging by $8 to $14. I now use a free USPS Zone lookup API call in Make.com (HTTP module) for accuracy. Added 30 seconds to the flow but eliminated the losses.

## The Honest Limitation

This system works beautifully for standard products with predictable costs. It falls apart for anything custom: embroidery (stitch count varies), all-over sublimation (artwork-dependent pricing), or multi-SKU orders where blanks mix. For those, I still quote manually — maybe 3 to 4 jobs a month. I could build branching logic for embroidery, but the ROI isn't there for my
