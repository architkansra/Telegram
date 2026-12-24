# Automation merch quote

# How I Automated Merch Quote Requests (And Cut Reply Time From 45 Minutes to Under 3)

I used to dread Monday mornings. Every weekend, 30 to 60 quote requests would pile up in our inbox for custom merchandise — hoodies, tote bags, enamel pins, stickers. Each one needed size breakdowns, print method comparisons, shipping estimates, and margin checks. I was manually copying specs into a spreadsheet, checking supplier price sheets, and writing replies. Forty-five minutes per quote, sometimes more.

I finally automated the whole flow. Here's what I built, what it costs, and the one trade-off that still bugs me.

## The Stack I Use

- **Typeform** for intake (free tier works for low volume; I pay $25/month for unlimited)
- **Make.com** (formerly Integromat) for the automation logic — $9/month for 10,000 ops
- **Google Sheets** as the price matrix and quote log
- **PandaDoc** for sending polished quote PDFs — $19/month
- **Gmail API** for sending the final reply

Total monthly cost: about $53. It replaced roughly 22 hours of my time per week.

## Step 1: Standardize the Intake Form

The biggest mistake I made early on was letting clients describe what they wanted in free text. "I need some hoodies for my team" is useless. I rebuilt the Typeform with required fields:

- Product type (dropdown: hoodie, tee, tote, pin, sticker, other)
- Quantity (number)
- Print method preference (screen print, DTG, embroidery, none)
- Colors (number of print colors)
- Shipping destination (ZIP code)
- Deadline (date field)

I also added one optional "notes" field for edge cases. Forcing structure upfront eliminated 80% of my back-and-forth emails.

## Step 2: Build the Price Matrix in Sheets

I created one Google Sheet with a tab for each product category. Each tab has columns for quantity tiers, base cost per unit, print cost per color, setup fee, and shipping estimate by zone. Roughly 60 rows total.

The key detail: I used VLOOKUP with approximate match on quantity. So a request for 47 hoodies pulls the 50-unit tier automatically. I round quantities up to the next tier in the form logic so the quote is always slightly conservative.

## Step 3: Wire It Together in Make.com

The scenario has five modules:

1. **Typeform webhook** triggers on new submission
2. **Google Sheets "Search Rows"** finds the matching product and quantity tier
3. **Google Sheets "Add Row"** logs the quote request with a unique ID (format: Q-YYYY-####, generated with a counter cell)
4. **PandaDoc "Create Document"** uses a template with merge fields for client name, product, quantity, unit price, total, and shipping
5. **Gmail "Send Email"** delivers the quote with the PandaDoc link

The Make scenario runs in about 8 seconds end to end. The client gets a quote email within 30 seconds of submitting the form.

## Step 4: The Template Matters More Than You Think

I spent two weeks refining the PandaDoc template. The first version was just a price list. Clients kept asking "what's included?" So I added sections for:

- What's included (printing, one revision, standard shipping)
- What's not included (rush fees, extra print locations, sample charges)
- Payment terms (50% deposit, 50% on delivery)
- Validity (14 days)

That last field reduced "is this price still good?" emails by almost nothing — turns out 14 days is too short for corporate buyers. I changed it to 30 days and saw fewer re-quotes.

## The Honest Trade-Off

Here's the limitation I haven't solved: **edge cases break everything.** If someone requests a product not in my matrix, or a quantity below my minimum, or a shipping destination outside my zones, the scenario fails silently or produces a garbage quote. I get a Slack notification from Make when a scenario errors, but I still have to handle those manually — about 6 to 10 per week.

I considered building a more complex branching logic to handle edge cases, but the maintenance cost wasn't worth it for 15% of requests. My rule now: if the form submission doesn't match a known product and tier, it routes to a manual review queue in a separate Sheet tab, and I email the client a "received, will follow up within 4 hours" auto-reply.

## What I'd Do Differently

I'd add a sanity-check email to myself for every automated quote, at least for the first month. I skipped this and sent out two quotes with wrong shipping zones because my ZIP-to-zone mapping had a gap. Catching those manually would have saved me from two awkward "sorry, price correction" emails.

## Results After 4 Months

- Average quote turnaround: 45 minutes → under 3 minutes
- Quote volume handled: 3x increase with no new hires
- Conversion rate on quotes: improved from roughly 18% to about 27% (faster response time was the main driver)
- Manual hours per week: dropped from ~22 to ~4 (edge cases only)

The system isn't fancy. It's just a chain of boring tools connected in the right order. But it works, it's cheap, and it lets me focus on the actual merchandise work instead of spreadsheet arithmetic.
