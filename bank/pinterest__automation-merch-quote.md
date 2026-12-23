# Automation merch quote

# How I Automated Merch Quotes and Cut Turnaround from Hours to Minutes

I run a small print-on-demand and custom merch operation, and for the first two years, quoting was the part of the job I dreaded most. Every inquiry meant opening a spreadsheet, cross-referencing blank garment costs, decoration method, quantity tiers, shipping weight, and margin — then typing it all into an email. A single quote took me roughly 25 to 40 minutes, and on busy weeks I was doing 15 to 20 of them. That's 10-plus hours a week just answering "how much?"

So I built an automated quote system. It's not fancy. It's a Google Sheet with a few formulas, a form front-end, and an email template that pulls values. But it cut my quoting time to under 2 minutes per request, and my response rate to customers went from "within a day" to "within an hour." Here's exactly how I built it, what I used, and where it still falls short.

## The Stack I Actually Use

Nothing exotic. Everything here is free or already in my workflow:

- **Google Forms** as the intake. Customer fills out product type, quantity, decoration method (screen print, DTG, embroidery, sublimation), number of colors, and shipping zip.
- **Google Sheets** as the pricing engine. The form dumps responses into a sheet. I keep one tab called `blanks` with garment costs from my suppliers (Bella+Canvas, Gildan, Next Level), one tab called `decoration` with per-unit decoration costs by method and quantity tier, and one tab called `quotes` where the form responses land.
- **Array formulas and VLOOKUP** to pull blank cost and decoration cost based on the customer's selections.
- **Sheet-to-email via Apps Script** — about 30 lines of JavaScript that triggers on form submit, builds an email from a template, and sends it to the customer with a CC to me.

Total monthly cost: $0. The only paid tool in the chain is my supplier relationship, which I had already.

## Step-by-Step: Building the Pricing Engine

**1. Standardize the inputs first.** Before any automation, I spent an afternoon writing down every product I quote. I ended up with 14 blank garments across 4 suppliers, 4 decoration methods, and 6 quantity tiers (1–24, 25–49, 50–99, 100–249, 250–499, 500+). If your inputs aren't standardized, the automation will just produce wrong answers faster.

**2. Build the `blanks` tab.** Columns: supplier, style number, style name, color, size range, cost per unit at each quantity tier, weight (for shipping). I update this tab once a month when suppliers change prices. I keep old versions in a separate archive tab so I can audit any quote later.

**3. Build the `decoration` tab.** Columns: method, unit cost at each tier, setup fee (screen print has one, DTG usually doesn't), per-color surcharge. Embroidery is priced by stitch count, so I added a column for "standard logo" vs "complex logo" with a flat upcharge for complex.

**4. Wire up the `quotes` tab with formulas.** When a form submission lands, I use VLOOKUP to pull blank cost and decoration cost based on the selections. Then:

- `total decoration = decoration unit cost × quantity + setup fee`
- `total blank cost = blank unit cost × quantity`
- `shipping estimate` — I use a flat weight-based lookup table I built from my ShipStation rate history. Not perfect, but within about 8% of actual.
- `subtotal = blanks + decoration + shipping`
- `margin = subtotal × 1.4` (my target is 40% gross margin on merch)
- `quote price = subtotal + margin`, rounded to the nearest $5 for psychological cleanliness

**5. Add the Apps Script email.** On form submit, it grabs the row, builds a plain-text email with the itemized breakdown, and sends it. I deliberately send a *text* email, not HTML — it looks more personal and customers reply more often. The script also drops a Slack notification to me so I know a quote went out and can follow up.

## The One Limitation I'll Be Honest About

My shipping estimate is a lookup table based on historical averages, not real-time carrier rates. For standard UPS Ground within the continental US it's accurate enough — usually within a dollar or two. But for oversized items (like a box of 500 hoodies) or for Alaska/Hawaii/Puerto Rico shipments, the estimate can be off by 15 to 25%. I flag those manually. I tried integrating the ShipStation API to get real rates, and it worked, but it added 3 to 4 seconds to every quote and broke twice when their endpoint changed. The simpler lookup table wins for my volume.

## What Changed Afterward

- Quote turnaround: ~30 minutes → ~90 seconds.
- I started sending quotes the same day instead of "within 24 hours." My close rate on quotes went from roughly 1 in 3 to about 1 in 2.
- I reclaimed roughly 9 hours a week. I put most of it into design work and client outreach, which is where the actual revenue is.
- One unexpected benefit: because every quote is now logged in one sheet, I can sort by "highest margin items" and "most requested blanks" and actually make stocking decisions based on data instead of vibes.

## If You Want to Copy This

Start with the form and the pricing sheet *only*. Get one full quote cycle working end to end before you touch the email automation. The most common mistake I see people make is automating the email first and then discovering their pricing formula has a bug — and now they're sending wrong prices to customers automatically, which is worse than slow.

Also: keep a manual override column. I have a column called `manual_adjustment` that lets me add or subtract a dollar amount before the email sends. Sales, rush fees, "this customer is a friend" discounts — all handled there. Automation should speed up the default, not remove your judgment.
