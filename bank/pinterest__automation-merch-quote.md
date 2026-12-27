# Automation merch quote

# How I Automated Merch Quotes and Stopped Losing Hours to Manual Pricing

If you've ever spent an evening manually calculating per-unit costs for a 50-piece custom hoodie order across three vendors, you already know the pain. I was doing that every single week for my print-on-demand shop, and the spreadsheets were eating more time than the actual design work.

Here's the system I built to automate merchandise quote generation, the tools that made it work, and the one trade-off I still wrestle with.

## What the Old Process Looked Like

Before automating anything, my quote workflow was a mess:

1. Client sends a request with product type, quantity, and design complexity
2. I open a spreadsheet with vendor pricing tiers
3. I manually look up base cost, apply quantity discounts, add markup percentage
4. I factor in shipping estimates based on destination
5. I type up a quote email and send it

Each quote took roughly 25-30 minutes. At 8-10 quotes per week, that's 4-5 hours of pure admin work. Worse, I made arithmetic errors about once every ten quotes, which meant awkward follow-up emails with corrected prices.

## The Automation Stack I Chose

I went with a three-layer approach using tools that already existed in my workflow:

**Layer 1: Form capture.** I replaced email-based requests with a Typeform embedded on my site. The form collects product type (dropdown), quantity (number field), design complexity (three-tier radio: simple, moderate, complex), and destination zip code. Total form completion time for clients: about 90 seconds.

**Layer 2: Calculation engine.** I used Zapier to connect Typeform submissions to a Google Sheets template. The spreadsheet has separate tabs for each product category (apparel, drinkware, accessories, stickers), each with vendor cost tables broken down by quantity brackets. The Zap writes the form data to a new row, and formulas calculate the quote automatically.

The formula structure for a basic apparel quote looks like this:

```
=VLOOKUP(quantity, vendor_table, 3, TRUE) * (1 + markup_percent) + shipping_estimate
```

I keep markup at 35% across the board, which covers overhead and leaves room for the occasional discount without going below margin.

**Layer 3: Delivery.** A second Zap triggers when a new row gets a calculated quote, formats it into a clean email template using Gmail, and sends it to the client with a 48-hour acceptance window. The email includes line-item breakdowns so clients can see exactly what they're paying for.

## The Numbers After Three Months

- Quote turnaround time dropped from 25-30 minutes to about 45 seconds (the only manual step is occasionally reviewing edge cases)
- Weekly admin time went from ~4.5 hours to under 30 minutes
- Quote error rate went from roughly 10% to effectively zero
- I started converting more requests because faster responses meant clients weren't shopping around while waiting

The biggest surprise was conversion rate. I expected speed to help, but I didn't expect a 20% bump in accepted quotes. Turns out, clients who get a professional-looking quote within five minutes of submitting a form are far more likely to commit than ones who wait a day.

## The Honest Trade-Off

Here's the limitation I live with: the system is only as good as my vendor cost tables. When a supplier changes pricing (which happens roughly every quarter), I have to manually update the spreadsheets. If I forget or lag behind, every quote that goes out is wrong until I catch it. I've built a monthly calendar reminder to audit vendor tables, but it's a manual patch on an otherwise automated system.

There's also a flexibility ceiling. The form handles standard requests beautifully, but complex multi-product orders or rush jobs with custom packaging still require manual quoting. About 15% of my requests fall into this category, and those go through the old process.

## If You're Building This Yourself

Start with one product category. Don't try to automate everything at once. I began with t-shirts only, got the formula logic dialed in, then expanded to hoodies, then drinkware, then stickers over a span of about six weeks.

Keep your markup consistent initially. Variable markups per product line sound sophisticated but add complexity that breaks formulas. I settled on 35% flat and only adjust downward for bulk orders over 200 units, where I drop to 28%.

Test with real clients before trusting it fully. I ran the automated system in parallel with manual quotes for two weeks, comparing outputs. I caught three formula errors during that period, all related to quantity bracket boundaries. Those would have been expensive mistakes with real clients.

The whole build took me about 12 hours spread across a weekend and a couple of evenings. The Zapier subscription runs $29/month at my tier, and Typeform is $25/month. Given that I reclaimed roughly 4 hours weekly, the math works out to something like $11 per hour of recovered time in direct costs, not counting the revenue impact of faster turnaround.

It's not a perfect system, but it removed the most tedious part of running a merch business, and I haven't looked back.
