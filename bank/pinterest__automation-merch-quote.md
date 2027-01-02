# Automation merch quote

# Automating Merch Quotes: My Setup That Cut Quote Time to 2 Minutes

I sell custom merch in small batches, and for two years I quoted every order by hand. A customer would DM a quantity and a design, I'd open a spreadsheet, calculate print cost, blank cost, shipping, margin, and reply. Each quote took 15 to 20 minutes. Half the time the customer ghosted anyway.

So I automated it. Not with a fancy SaaS. With a Google Sheet, a form, and a single email template. Now a quote lands in someone's inbox in about two minutes, and I only touch the orders that actually convert.

Here's the exact setup.

## What I automated (and what I didn't)

I automated the math and the first reply. I did not automate the final order confirmation, because I still want to eyeball rush fees and special finishes before anyone pays.

That boundary matters. Fully automated quoting can quote you into a loss if a customer asks for something weird.

## The stack

- **Google Forms** — customer-facing intake
- **Google Sheets** — pricing brain
- **Apps Script** — glues form to sheet to email
- **Gmail** — sends the quote
- **Stripe Payment Link** — collected later, manually attached

Total cost: zero beyond what I already pay for Google Workspace.

## Step 1: Build the intake form

Keep it short. Every extra field kills conversions. Mine has six fields:

1. Email
2. Product type (dropdown: tee, hoodie, tote, cap)
3. Quantity (number)
4. Print locations (checkboxes: front, back, sleeve)
5. Colors in design (1-4)
6. Deadline (dropdown: standard, rush, super rush)

That's it. No name, no address, no "tell me about your brand." I collect the rest after they accept the quote.

## Step 2: The pricing sheet

This is where the real work happens. One sheet with three tabs.

**Tab 1 — Blank costs.** Rows are products, columns are quantity tiers.

| Product | 1-24 | 25-49 | 50-99 | 100+ |
|---|---|---|---|---|
| Tee | 6.50 | 5.75 | 5.00 | 4.25 |
| Hoodie | 18.00 | 16.50 | 15.00 | 13.75 |
| Tote | 4.00 | 3.50 | 3.00 | 2.60 |
| Cap | 9.00 | 8.25 | 7.50 | 7.00 |

**Tab 2 — Print costs.** Per location, per color count.

| Locations | 1 color | 2 colors | 3 colors | 4 colors |
|---|---|---|---|---|
| 1 | 2.50 | 3.75 | 5.00 | 6.25 |
| 2 | 4.00 | 6.00 | 8.00 | 10.00 |
| 3 | 5.50 | 8.25 | 11.00 | 13.75 |

**Tab 3 — Fees and margin.** Shipping flat rate 4.50, rush multiplier 1.25, super rush 1.50, target margin 40 percent.

## Step 3: The Apps Script

The script fires on form submission. It does four things:

1. Looks up blank cost by product and quantity tier.
2. Looks up print cost by location count and color count.
3. Applies margin and rush multiplier.
4. Sends an email with the total and a reply-to address.

Roughly 60 lines of JavaScript. The trickiest part was the quantity tier lookup, which I solved with a simple `VLOOKUP`-style match on an array of breakpoints instead of hardcoding ranges.

## Step 4: The email template

Subject line: "Your merch quote — [product] x [quantity]"

Body:

> Hi,
>
> Thanks for the request. Here's your quote:
>
> - Product: [product]
> - Quantity: [qty]
> - Print: [locations] locations, [colors] colors
> - Unit price: $[unit]
> - Total: $[total]
> - Lead time: [days] business days
>
> To proceed, reply to this email with your artwork files and I'll send a payment link. Quotes hold for 14 days.
>
> — [name]

Two things I learned the hard way. First, always include the lead time. Customers who don't know the timeline ask three follow-up emails. Second, state the hold period. It creates gentle urgency and gives me a clean reason to follow up.

## The numbers after six months

- Average quote time: 2 minutes (down from 15-20)
- Quotes sent per week: ~18
- Conversion rate: 31 percent (was ~22 percent when I quoted manually)
- Revenue per converted order: up 12 percent, because I stopped rounding down out of habit

The conversion bump surprised me. I think it's speed. A quote in two minutes feels like a real business; a quote in two days feels like a hobby.

## The honest trade-off

Automation removed my ability to soften prices for friends, nonprofits, and repeat customers in the moment. The quote that goes out is the quote. I can still override it, but now I have to consciously decide to do that, which means I do it less often. Net effect: my margin is healthier, and a few friends get quoted full price. I'm fine with that trade.

## Pinterest-friendly takeaways

If you're pinning this for later:

- Form with 6 fields max
- Three-tab pricing sheet: blanks, prints, fees/margin
- Apps Script on form submit
- Email includes unit price, total, lead time, 14-day hold
- Keep manual confirmation before payment

Set aside one weekend. The sheet takes most of Saturday; the script takes Sunday morning. After that, quoting is a two
