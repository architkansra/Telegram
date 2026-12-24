# Automation merch quote

# Automating Merch Quotes: How I Stopped Manually Pricing Every Order

I run a small custom merchandise shop. For the first eighteen months, every quote went through me personally. A customer would email asking for 200 embroidered hoodies in three colors, and I'd open three tabs, check supplier pricing, add embroidery cost, calculate shipping, and type out a reply. That took about twelve minutes per quote. On a busy day with fifteen quote requests, that's three hours of pure administrative work, and I was still losing track of who I'd replied to.

I knew the math was simple. The problem was repetition. So I built an automation that now handles roughly seventy percent of my inbound quote requests without me touching them.

## What the Automation Actually Does

The system has four stages: intake, pricing, formatting, and delivery. Here's how each one works.

**Intake.** Every quote request comes through a single form on my site built with Typeform. The form collects: product type, quantity, number of colors for print or embroidery, sizes needed, and shipping destination zip code. Typeform pushes each submission as JSON to a webhook I set up in Make (formerly Integromat). That webhook is the entry point for everything.

**Pricing.** Inside Make, I run a series of modules. First, a lookup module checks a Google Sheet where I maintain supplier pricing tables. The sheet has columns for product SKU, base price at quantity tiers (50, 100, 250, 500, 1000), print method surcharges, and color count multipliers. The module finds the matching row by SKU and returns the relevant price columns. Then a math module applies my margin (I use 38% markup across the board), adds per-unit embroidery or screen print cost from a second sheet tab, and calculates estimated shipping based on zip code zone mapping I built from a USPS rate chart.

**Formatting.** The calculated numbers pass to a template engine inside Make that generates a clean HTML email. It includes line-item breakdown, total per unit, total order cost, estimated turnaround time, and a link to accept and pay a deposit.

**Delivery.** The email sends automatically through Gmail. A copy logs to my CRM (I use HubSpot's free tier) as a deal with the quote attached. I get a Slack notification so I can review the quote within an hour if I want to adjust anything.

## The Numbers That Matter

Before automation: 12 minutes per quote, 15 quotes per day peak, roughly 3 hours daily.

After automation: 45 seconds to review each auto-generated quote. I still review every single one because I don't fully trust the system with custom or edge-case orders. But 45 seconds versus 12 minutes is a meaningful difference. On a 15-quote day I spend about 11 minutes reviewing instead of 3 hours.

The system handles about 70% of requests fully automatically. The remaining 30% require manual pricing because the request involves something my sheets don't cover: custom dye colors, specialty fabrics, or quantities below my 50-unit minimum.

## Building It: The Actual Steps

Here's the build sequence if you want to replicate this.

1. **Audit your last 50 quotes.** Write down every variable that affected price. For me it was product, quantity, print method, color count, and destination zone. If you can't express a price variable as a column in a spreadsheet, your automation won't handle it.

2. **Build the pricing sheet.** One tab per product category. Columns for SKU, base price at each quantity tier, surcharge columns, and shipping zone costs. Keep it flat. No nested formulas that reference other sheets. Make reads it better that way.

3. **Set up the form.** Typeform works well because it handles conditional logic. If someone selects "embroidery," the form asks for stitch count range. If they select "screen print," it asks for color count. This keeps the data clean.

4. **Build the Make scenario.** Start with the webhook trigger. Add the Google Sheets lookup module. Add math modules for each calculation step. Test with a dummy submission before connecting the email module. I made the mistake of sending test emails to real customers during my first build. Use a dummy address.

5. **Create the email template.** Keep it plain. Bullet points, bold totals, clear call to action. Over-designed quote emails get ignored. Mine looks like a structured text message, not a brochure.

6. **Add logging.** The HubSpot deal creation step means I have a searchable record of every quote. If a customer replies two weeks later asking "what was the price again," I can find it in seconds.

7. **Set up alerts.** The Slack notification includes the customer name, product, and total. If something looks wrong, I can pause the scenario in Make before the next quote sends.

## The Honest Limitation

The system breaks when a customer submits incomplete or ambiguous information. Someone types "about 100 shirts" in a quantity field, or selects "screen print" but leaves color count blank. Make doesn't know what to do with that. My scenario has a router module that checks for missing required fields and routes those submissions to a manual review queue instead of auto-pricing. That queue still takes my time.

The other limitation is supplier price drift. My Google Sheet is only as current as I keep it. When a supplier raises prices mid-season, every quote the system generates for the next week is wrong until I update the sheet. I now set a calendar reminder to review supplier pricing every two weeks. It takes twenty minutes and prevents the embarrassing situation of quoting below cost.

## What I'd Do Differently

I'd start with a smaller scope. My first version tried to handle every product category and every print method. It took three weeks to build and had bugs everywhere. I should have automated just hoodie quotes first, proven it worked for a month, then expanded. The modular approach would have saved me debugging time and given me confidence earlier.

If you're pricing merch manually right now and losing hours to it, the build is worth the weekend. Start with your highest-volume product. Get that one automated. Then expand.
