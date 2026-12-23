# Automation merch quote

# Automating Merch Quotes: The Spreadsheet That Replaced My 3-Hour Quote Marathons

I sell custom merchandise on the side — screen-printed tees, embroidered hats, the usual. For the first two years, every single quote request meant opening a blank spreadsheet, pulling up supplier pricing PDFs, doing manual math for print locations, ink colors, and quantity breaks, then typing it all into an email. Three hours per quote, sometimes more, and I'd lose half of them because the customer had already found someone faster.

Then I built one automated quote calculator. It took a weekend. It paid for itself in the first week.

## What the Calculator Actually Does

The core idea is simple: a single Google Sheet where a customer (or me, on their behalf) types in three things — product type, quantity, and number of print locations — and gets back a line-item price breakdown in under ten seconds.

Here's what's inside it:

- **Product catalog sheet.** Every blank we offer with base cost per unit. Gildan 5000 at $3.10, Bella+Canvas 3001 at $4.80, Richardson 112 snapback at $9.40. Updated manually when supplier prices change — maybe four times a year.
- **Print pricing matrix.** Screen print runs $1.80 per location for 1–24 units, $1.20 for 25–49, $0.85 for 50–99, $0.65 for 100+. Embroidery is flat $3.50 per thousand stitches. DTG is $4.50 per print regardless of quantity.
- **Setup fee logic.** $35 per screen per color. If the design has three colors, that's $105 in setup, amortized across the order.
- **Margin rule.** Everything marked up 2.4x. That's not a magic number — it's what I need to cover shipping supplies, my time, and the occasional misprint.
- **Tax and shipping estimator.** Flat $12 shipping for orders under $100, free above. Tax pulled from a lookup by state.

## The Automation Layer

The spreadsheet alone saved me hours. But the real win was connecting it to my workflow.

I use Google Sheets plus a free tier of Zapier (100 tasks/month, which is plenty for my volume). When someone submits my Typeform quote request — product, quantity, colors, logo file upload — Zapier pushes that data into the calculator sheet as a new row. The sheet computes the price. Then a second Zap emails the customer a formatted quote within ninety seconds.

Ninety seconds. From inquiry to quote in their inbox.

Before the automation, my average response time was about fourteen hours. After, it dropped to under two minutes. My close rate went from roughly 30% to about 55%. I can't prove the automation alone caused that — I also improved my follow-up emails around the same time — but the speed difference is real and customers mention it.

## The Honest Trade-off

The limitation: this system only works for standard orders. The moment someone wants foil printing, sublimation on performance fabric, or a multi-location print with underbase on dark garments, the calculator falls apart. I have a "custom quote" flag that routes those to me manually. About 15% of requests need human attention. That's fine — those tend to be the higher-margin jobs anyway, and I'd rather spend my time there than crunching numbers on a 24-pack of white tees.

The other catch: I maintain the pricing tables myself. If a supplier raises base costs and I forget to update the sheet, I eat the difference. I've done it twice. Now I have a calendar reminder every sixty days to verify supplier pricing against my catalog sheet. Five minutes of checking, no surprises.

## Start Smaller Than You Think

If you want to build this, don't start with automation. Start with the spreadsheet. Get the math right first. Test it against ten real past quotes. Once the numbers match what you'd actually charge, then layer on Typeform and Zapier. If you automate a broken formula, you just send wrong prices faster — and that's worse than being slow.
