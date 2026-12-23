# Automation merch quote

# Automating Merch Quotes: From 45-Minute Spreadsheets to 90-Second Estimates

I used to spend the better part of an hour building a single quote for a custom merch order. Pulling blank costs, checking print-area pricing, adding setup fees, factoring in quantity breaks, emailing a PDF. Repeat that ten times a day and you've lost your whole afternoon to arithmetic.

The fix wasn't a fancy SaaS platform. It was a quoting calculator wired into my order form, fed by a cost sheet I maintain once a month.

## What the system actually does

When a customer submits a request through my Typeform, the form captures three things: item type (hoodie, tee, mug, tote), quantity, and print method (DTG, screen print, embroidery). That submission triggers a Zapier webhook, which pushes the data into a Google Sheet I built as my quoting engine.

The sheet has one tab called `cost_matrix` where I store my actual per-unit blank costs, print costs by method, and quantity-break thresholds. A second tab called `quote_calc` runs the math. It pulls the matching cost row using `INDEX/MATCH` on item type and print method, applies the quantity-break discount, adds setup fees where applicable, and multiplies by a margin I set at 1.6x. The result is a single cell: the quote number.

From there, Zapier takes that number and emails the customer a templated response with the price, turnaround estimate, and a link to pay a deposit. Total time from form submission to quote in their inbox: about 90 seconds.

## The numbers that made it worth building

Before automating, I quoted roughly 8 orders a day and closed about 3. After, I quote 25+ a day and close 9. The close rate went up partly because speed matters — customers who get a quote in two minutes buy more often than ones who wait until tomorrow. Average order value stayed flat around $420, but volume nearly tripled, which is where the revenue jump came from.

The build itself took a weekend: four hours on the spreadsheet logic, two hours on the Typeform, one hour wiring Zapier. Tools cost me about $29 a month (Zapier Starter plan plus Typeform Basic). The spreadsheet is free.

## The limitation I keep hitting

Quantity breaks are where this gets fragile. My sheet handles them with nested `IF` statements keyed to thresholds like 24, 48, 72, and 144 units. When a supplier changes their tier structure — say they drop the 48-unit break and replace it with 50 — I have to manually update the formula logic, not just the cost numbers. I've broken quotes twice by updating costs but forgetting the threshold logic. Now I run a test quote at each tier every time I touch the matrix, and I keep a backup copy of the working sheet before any edits.

The system also can't handle mixed orders well. If someone wants 24 hoodies and 12 tees in one quote, the current setup runs them as separate line items and I have to manually combine. I could rebuild with array formulas, but for now the manual combine takes 30 seconds and doesn't justify the rebuild time.

## What I'd tell someone starting from zero

Build the cost matrix first. Get your real per-unit numbers from suppliers, including freight. Then build the calculation tab. Only after both work perfectly, connect the form and email layer. Most people build the automation first and discover their cost data is wrong, which means every quote is wrong — fast. Speed doesn't help if the math is off.
