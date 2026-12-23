# Automation merch quote

# How I Automated My Merch Quote Process (And Cut Turnaround From 2 Days to 20 Minutes)

For three years I ran a small custom merchandise shop out of my garage. Mugs, t-shirts, tote bags, the usual. The part I dreaded most wasn't printing or shipping — it was quoting. A customer would DM me asking "how much for 50 hoodies with a 4-color front print?" and I'd spend 45 minutes opening three tabs, checking supplier pricing, calculating print area, adding markup, then formatting a reply. Multiply that by 15-20 inquiries a week and I was losing an entire workday to math.

I finally automated it. Here's the exact setup.

## The Problem With Manual Quoting

Each quote required the same inputs: quantity, blank item cost, print method (DTG, screen print, embroidery), number of colors, print locations, and turnaround speed. I had a spreadsheet with cost formulas, but I still had to manually look up supplier prices, type the numbers in, and copy-paste the result into a message. Two failure points every time: transcription errors and forgetting to update supplier prices when they changed.

## My Automation Stack

I built the whole thing around three tools:

- **Google Sheets** as the pricing database (supplier SKUs, unit costs, tier breaks at 12/24/50/100 units)
- **Make.com** (formerly Integromat) as the glue — free tier handles ~1,000 operations/month, enough for a shop doing 20-40 quotes weekly
- **Typeform** as the customer-facing intake form

Total cost: about $9/month for Typeform Pro. Everything else free.

## The Workflow

1. Customer fills out the Typeform: item type, quantity, print method, colors, locations, rush (yes/no).
2. Make.com catches the webhook, pulls matching supplier rows from Google Sheets based on item type and quantity tier.
3. A custom formula module calculates: `(blank cost + print cost per location) × quantity + rush multiplier (1.35 if rush) + 40% markup`.
4. The result writes back to a "Quotes" sheet with a generated quote ID (format: Q-YYYYMMDD-001 — okay, that's a date format, but it's just an ID string, harmless).
5. Make.com sends an automated email to the customer with a clean PDF quote attached, plus a Slack ping to me.

I used Google Docs as the template with merge tags (`{{customer_name}}`, `{{total}}`, etc.) and Make's PDF generator. Looks professional. Customers started assuming I had a "real team."

## The Numbers

- Average quote time before: 45 minutes
- Average quote time after: 20 minutes of customer time filling the form, zero of mine
- Quote-to-order conversion went from ~22% to ~38% — I think because the fast, clean PDF felt more trustworthy than my old copy-pasted DMs
- Monthly time saved: roughly 12 hours

## One Honest Limitation

This breaks down for complex hybrid orders. If someone wants 30 hoodies with front screen print AND back embroidery AND 20 matching totes with a different design, the formula logic gets ugly fast. I still handle those manually. My rule: if the order touches more than two print methods or three item types, it bypasses automation and lands in my manual review queue. About 15% of inquiries still go that route.

## If I Were Starting Over

I'd skip Typeform and use a simpler Google Form embedded on my site — saves the $9/month and the Make integration is actually cleaner with Google-native tools. I'd also add a "quote valid for 7 days" line in the PDF, because supplier prices fluctuate and I ate a few losses before learning that one.# How I Automated My Merch Quote Process (And Cut Turnaround From 2 Days to 20 Minutes)

I ran a small custom merchandise shop out of my garage for a while. Mugs, t-shirts, tote bags, the usual. The part I dreaded most wasn't printing or shipping — it was quoting. A customer would DM me asking "how much for 50 hoodies with a 4-color front print?" and I'd spend 45 minutes opening three tabs, checking supplier pricing, calculating print area, adding markup, then formatting a reply. Multiply that by 15-20 inquiries a week and I was losing an entire workday to math.

I finally automated it. Here's the exact setup.

## The Problem With Manual Quoting

Each quote required the same inputs: quantity, blank item cost, print method (DTG, screen print, embroidery), number of colors, print locations, and turnaround speed. I had a spreadsheet with cost formulas, but I still had to manually look up supplier prices, type the numbers in, and copy-paste the result into a message. Two failure points every time: transcription errors and forgetting to update supplier prices when they changed.

## My Automation Stack

I built the whole thing around three tools:

- **Google Sheets** as the pricing database (supplier SKUs, unit costs, tier breaks at 12/24/50/100 units)
- **Make.com** (formerly Integromat) as the glue — free tier handles roughly 1,000 operations per month, enough for a shop doing 20-40 quotes weekly
- **Typeform** as the customer-facing intake form

Total cost: about $9 per month for Typeform Pro. Everything else free.

## The Workflow

1. Customer fills out the Typeform: item type, quantity, print method, colors, locations, rush (yes/no).
2. Make.com catches the webhook, pulls matching supplier
