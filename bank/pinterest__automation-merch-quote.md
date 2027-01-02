# Automation merch quote

# How I Automated Merch Quotes With a Simple Spreadsheet Pipeline

Merch quotes used to eat two hours of my day. A customer would ask "how much for 50 custom hoodies?" and I'd open three vendor tabs, check pricing tiers, calculate shipping, add margin, and type it all into an email. Then they'd change the quantity to 75 and I'd start over.

Now the whole thing takes about ninety seconds and most of that is the customer typing their own request.

## The Setup

I built the pipeline around Google Sheets because that's what I already had open. Three tabs do the heavy lifting.

**Tab 1: Price Matrix.** One row per product, one column per quantity break. Hoodies at 25, 50, 100, 250 units. Each cell holds the unit cost from my supplier at that tier, including blank garment plus decoration. I update this tab roughly once a month when suppliers send new price lists. That monthly update takes about fifteen minutes.

**Tab 2: Quote Builder.** This is where the magic happens. A dropdown selects the product. Another dropdown selects quantity. VLOOKUP pulls the unit cost from Tab 1. Then three formula rows calculate shipping (flat rate per box, estimated from historical orders), my margin (35% on cost), and a small rush fee toggle. The final number lands in a single cell highlighted in green.

**Tab 3: Customer Log.** Name, email, product, quantity, quoted price, date, and a status column (Sent / Won / Lost). Nothing fancy. Just a record I can filter later to see which products quote best.

## The Automation Layer

The spreadsheet alone saved time but I still had to copy numbers into emails manually. So I added a free Zapier plan with two zaps.

Zap one: When a new row appears in a Google Form (embedded on my site's quote page), it creates a new row in the Customer Log tab and triggers a calculation in the Quote Builder tab. The customer fills out product, quantity, and color. That's it.

Zap two: When the Quote Builder's green cell updates, Zapier sends me a Slack message with the quote total and customer email. I review, tweak if needed, and reply. The customer gets a human response with a number that took me thirty seconds to generate instead of twenty minutes.

Total monthly cost: zero. Zapier's free tier covers about a hundred tasks per month and that's plenty for a small shop.

## The Honest Trade-Off

The system breaks when a customer wants something outside the matrix. Embroidery on a hat with a specific thread count. A custom dye color that requires a minimum of 500 units. A mix of products in one order. The formula handles single-product, single-quantity quotes beautifully. Anything custom still requires manual quoting and that accounts for roughly thirty percent of my inquiries.

I considered building a more complex version with nested IF statements and product-mix calculators. After a weekend of trying, I realized the edge cases multiply fast and I was spending more time maintaining formulas than I was saving. The current setup handles seventy percent of quotes instantly. The remaining thirty percent get personal attention, which honestly is where the higher-margin orders live anyway.

So the automation doesn't replace my brain. It removes the repetitive math so I can spend that energy on the complex quotes that actually grow the business.

## Quick Recap

- Google Sheets with three tabs (Price Matrix, Quote Builder, Customer Log)
- Two Zapier zaps connecting a web form to the spreadsheet and Slack
- Fifteen minutes monthly to update supplier pricing
- Handles roughly seventy percent of quote requests automatically
- Zero monthly software cost

If you're quoting merch manually more than five times a week, this setup pays for itself in the first afternoon. The only investment is an hour of formula building and the willingness to keep the price matrix current.
