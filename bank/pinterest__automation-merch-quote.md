# Automation merch quote

# Automating Merch Quotes: How I Stopped Losing Money on Custom Orders

I run a small merch side business — t-shirts, mugs, tote bags, the usual. For the first year I quoted everything by hand in a Google Sheet. I'd copy the base cost, multiply by quantity, add print cost, guess at a profit margin, and send a number. Half the time I forgot to add shipping. Once I quoted a 50-shirt order at $8.50 each and forgot the screen setup fee entirely — ate $75 on that job.

So I built an automated quote system. Nothing fancy. It's a single Airtable base with three tables, two formulas, and a Zapier trigger that emails me when a quote form gets submitted. Here's the exact setup.

## The three tables

**Products.** One row per SKU. Columns: item name, supplier base cost, print method (screen, DTG, embroidery), print cost per unit, minimum quantity, and a "setup fee" field that's only filled for screen print orders. I keep about 40 rows.

**Quote requests.** This is the intake table. A public Airtable form on my site collects: client name, email, item (linked to Products), quantity, number of print locations (front, back, sleeve), and rush flag (yes/no). Airtable creates a row when someone submits.

**Quotes.** The output table. Each row links to a quote request. Formulas calculate:

- Unit cost = base cost + (print cost × number of locations)
- If rush = yes: unit cost × 1.25
- Setup fee added once if screen print
- Subtotal = unit cost × quantity
- Shipping estimate = quantity × 1.15 (I round up, always)
- Margin = subtotal × 1.4 (my 40% markup, built in)
- Total = margin + shipping + setup fee

## The automation

One Zapier zap. Trigger: new record in "Quote requests." Action: create record in "Quotes" table using the linked product data. Then a second action emails me with the total and the client's email so I can review and send it manually.

I don't auto-send quotes to clients. I eyeball every one before it goes out. That's the trade-off I deliberately kept — automation handles the math, I handle the judgment. Took me two bad auto-sent quotes to learn that. One had a quantity typo (400 instead of 40) and I quoted a $4,200 order at $420. Never again.

## What it actually saved

Before: 15–20 minutes per quote, and I'd do 6–8 a day, so 2+ hours daily. After: 2–3 minutes to review and send. I also stopped underpricing. My margins went from "somewhere around 30%" to a measured 38–42% because the formula doesn't forget setup fees or rush premiums.

## The honest limitation

Airtable's formula fields can't conditionally format by product type without nested IF statements, and my screen print setup fee logic is genuinely ugly — a nested IF with four branches. It works, but if I add a fifth print method it'll break. I've been meaning to move the pricing logic into a small Python script that writes back to Airtable via API, but it hasn't been worth the 3 hours yet.

If you're quoting more than 10 orders a day, build this. Below that, a well-formatted spreadsheet template with locked formula cells is probably enough.
