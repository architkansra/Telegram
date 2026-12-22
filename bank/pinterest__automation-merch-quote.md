# Automation merch quote

# Automating Merch Quotes: How I Cut Quote Time From 45 Minutes to 4

For a long time, I dreaded Mondays. That was quote day. A buyer emails asking for 500 custom hoodies with embroidery, I'd dig through price sheets, call the supplier for current blanks pricing, calculate decoration per location, add margin, format it in a PDF, and send. Forty-five minutes per quote, sometimes more if the supplier didn't answer. I was doing 12-15 quotes a week. That's nearly a full workday gone.

I now do those same quotes in about four minutes each. Here's the system I built, what it actually costs, and where it still breaks.

## The Stack

Three tools, roughly $70/month total:

- **Google Sheets** as the pricing database (free). One tab per supplier, columns for blank cost, decoration type, per-unit price breaks at 24/48/72/144/288/500/1000, freight estimates by zone, and margin target.
- **Make.com** (formerly Integromat) at $16/month for 10,000 operations. This is the glue. It watches a Gmail label called "quote-request", parses the email, runs the calculation, generates the PDF, and drafts the reply.
- **PandaDoc** at $49/month for the quote template with e-signature. I could have used a free PDF generator, but PandaDoc gives me open-tracking and lets buyers approve directly, which cut my close rate from "maybe 30%" to something I can actually see.

Total: about $780/year. I recovered that in the first two weeks.

## The Workflow

**Step 1: Standardize the intake.** This was the hardest part. Buyers send vague emails: "500 hoodies, navy, with our logo, need them by Friday." Useless for automation. I created a one-page quote request form on my site (Jotform, free tier) with dropdowns: garment type, quantity, decoration method (screen print, embroidery, heat transfer, DTG), number of print locations, number of thread colors, delivery ZIP. Now 80% of requests come through structured data. The other 20% I still handle by hand, and I'm fine with that.

**Step 2: The Make.com scenario.** When a form submits, Make pulls the data, looks up the supplier tab in Google Sheets using the garment type and quantity, calculates:
- Blank cost × quantity
- Decoration cost based on method and locations
- Freight (I use a flat table by ZIP zone, 1-8, not real-time carrier quotes — more on this below)
- My margin (I use 42% markup on total cost, which lands around 30% margin)
- Round to the nearest dollar, add a "good for 14 days" note

**Step 3: PDF generation.** Make sends the variables to PandaDoc via API. PandaDoc populates the quote template — line items, terms, logo, signature block. Returns a PDF link. Make emails it to the buyer from my address with a pre-written but personalized body.

**Step 4: Follow-up automation.** If PandaDoc shows the quote unopened after 48 hours, Make sends a nudge. If opened but not signed after 72 hours, it sends a different nudge offering a price break at next quantity tier. This single addition recovered about 8 deals last quarter that I would have forgotten about.

## The Honest Limitation

Freight. My flat zone table is wrong often enough to matter. I charge a fixed estimate per zone, and actual carrier rates swing 15-25% depending on weight and dimensions. On large orders I sometimes eat $200-400 in shipping variance. I've considered integrating EasyPost for real-time rates, but that adds API complexity and the quotes would change if I re-ran them, which confuses buyers. My compromise: I pad freight by 12% and reconcile at invoicing. Most buyers don't notice; a few push back and I eat the difference to keep them. If you're doing small, light items this matters less. For heavy fleece and bulk hoodies, it matters a lot.

## Time Math

Before: ~45 min × 13 quotes = 9.75 hours/week.
After: ~4 min × 13 quotes = 52 minutes/week, plus about 30 min/week maintaining price sheets when suppliers update.
Net saved: roughly 9 hours/week. At my effective rate, that's the difference between a sustainable business and burnout.

## What I'd Do Differently

Start with the intake form before building anything else. I built the automation first, then realized half my emails had no usable data. The form is the bottleneck, not the calculation. Also, lock your margin targets in writing before automating — I changed mine three times in month one, which meant re-running scenarios and re-issuing quotes. Pick a number, ship it, adjust next quarter.

If you're quoting custom merch and spending more time generating numbers than selling, this setup pays for itself fast. Start with the form. Everything else follows.
