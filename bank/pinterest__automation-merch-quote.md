# Automation merch quote

# How I Automated Merch Quotes and Cut My Turnaround From 48 Hours to 4 Minutes

I run a small custom merchandise shop, and for the first two years of business, quoting was the part of the job I hated most. A customer would email asking for 250 embroidered hats in two colors, and I'd spend the better part of an afternoon emailing suppliers, checking price breaks, calculating embroidery stitch counts, and typing up a PDF. Forty-eight hours later, they'd have a quote. By then, half of them had already gone elsewhere.

The fix wasn't hiring someone. It was building a quoting pipeline that runs itself. Here's exactly how I did it, what it costs, and the one thing it still can't do.

## The Problem in Numbers

Before automation, my average quote took 38 minutes to produce. I was doing 12 to 15 quotes a week. That's roughly 8 to 9 hours weekly spent on work that never guaranteed revenue. My close rate on quotes was 22%, meaning about 78% of that time was pure overhead.

After automation, a quote generates in under 4 minutes of my time — mostly just reviewing the output before sending. Close rate climbed to 31%, partly because speed itself signals professionalism.

## The Stack I Use

Nothing here requires code. If you can use spreadsheets and Zapier, you can build this.

**1. A structured intake form.** I replaced email with a Typeform that asks for: product type (dropdown of my 12 most common SKUs), quantity, number of colors/locations, decoration method (embroidery, screen print, DTG, sublimation), ship-to zip code, and deadline. Required fields only. No free-text "tell me about your project" boxes — those kill automation because they're unparseable.

**2. A Google Sheet as the pricing engine.** This is the core. I built a lookup table with supplier cost tiers for each SKU at quantity breakpoints: 1-24, 25-49, 50-99, 100-249, 250-499, 500+. Each row has base item cost, decoration cost per unit by method, digitizing/ setup fee, and freight estimate by zip zone. The quote sheet pulls from this with INDEX/MATCH formulas based on the form inputs. A second tab calculates my markup (I use 2.4x on hard costs for most items, 1.8x for premium items over $40 unit cost).

**3. Zapier as the glue.** When Typeform submits, Zapier creates a row in the quote sheet, runs the calculation (the formulas are already there, Zapier just triggers a recalculation notification), and generates a PDF quote via DocuSign's template builder. The PDF pulls in line items, pricing, lead time, and a terms block.

**4. Email delivery.** Zapier sends the PDF from my business email with a subject line of "Your quote: [product] x [qty] — [company name]" and a body that includes a Calendly link for a 10-minute call if they want to discuss. That Calendly link is where my human time actually goes now.

## The Quote Itself: What I Include

Every quote has the same five sections. Consistency matters because customers compare.

- **Line item breakdown** — unit cost, qty, extended cost. No hiding margin in "misc fees."
- **Decoration details** — stitch count estimate, number of print colors, print locations. This is where competitors get vague, and specificity builds trust.
- **Lead time** — production days + shipping days, stated separately. I quote 10-12 business days production for standard orders, 15-18 for complex multi-location.
- **Freight** — actual estimated freight, not "freight TBD." I eat small variances; customers hate surprises.
- **Terms** — 50% deposit to start, balance before ship. Net-15 for established accounts only.

## Setup Time and Cost

Building this took me about three weekends — roughly 18 hours total. The first weekend was mapping the pricing table. The second was Zapier wiring and testing with fake submissions. The third was PDF template design and edge-case fixing (multi-location prints, rush orders, split shipments).

Monthly tool costs: Typeform ($25), Zapier ($29.99 for the multi-step plan I need), DocuSign ($10 for templates). About $65/month. Against 8+ hours of labor at even a conservative $25/hour valuation, that's $200+/month in recovered time. The math works.

## The One Honest Limitation

Complex custom orders still break this. Anything with unusual decoration (large-format sublimation wraps, mixed-media combining embroidery and print on the same garment, or non-standard blanks I have to source from outside my supplier network) requires manual quoting. That's about 15% of my inquiries. For those, I have a "complex quote" flag in Typeform that routes to me directly with a different email template saying I'll follow up within 24 hours with a custom proposal.

I tried to automate those too, and the failure mode was ugly: the pricing table would either overquote and lose the deal, or underquote and eat margin. The honest answer is that some quotes need human judgment, and pretending otherwise costs money. I'd rather spend 40 minutes on a $4,000 complex order quote than lose $600 in margin to a formula.

## What I'd Do Differently

I'd build the pricing table first and validate it against 20 real past orders before wiring any automation. I actually built Zapier flows first, then discovered my pricing tiers had gaps (I had no breakpoint between 49 and 100 units, so anything at 60 units quoted at the 100-unit rate and I undercharged). Fixing that after the fact meant retesting every Zap. Price the spreadsheet first, automate second.

If you're doing under 5 quotes a week, this is overkill. Just use a quote template. But past about 8 to 10 weekly, the time savings compound fast, and the consistency actually wins deals you'd otherwise lose to faster competitors.
