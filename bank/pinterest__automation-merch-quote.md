# Automation merch quote

# Automating Merch Quotes: A Setup That Actually Saves Hours

I run a small merchandise business, and for the first year every quote was a manual spreadsheet ritual. A customer would email asking for 250 embroidered hoodies, I'd open three supplier tabs, copy unit prices into a sheet, add decoration fees, guess freight, and send a PDF. Two hours per quote, sometimes more, and I was doing it for every inbound lead.

The fix wasn't a new tool. It was chaining the tools I already had into one path with no manual handoffs.

Here's the pipeline I built:

**1. Intake.** Every quote request now starts as a Typeform. Fields are strict: item type, quantity, decoration method, color count, delivery ZIP, and deadline. No free-text "misc notes" field. That field was the single biggest source of rework, because vague notes forced a follow-up email before I could price anything.

**2. Routing.** Zapier watches the Typeform. On submission it creates a row in Airtable with the parsed fields and a calculated quantity tier. The tier drives pricing: 1–49 units, 50–249, 250–499, 500+. Suppliers price by tier, so getting the tier right upfront removes a whole class of errors.

**3. Cost lookup.** Airtable holds my supplier price tables, one table per decoration method. A formula column pulls the base unit cost for the item, another pulls the decoration fee, a third adds freight using a flat table keyed to ZIP prefix. I refresh these tables quarterly from supplier catalogs. That refresh is the one manual task I kept on purpose, because supplier pricing changes and I want to verify it.

**4. Quote generation.** Zapier sends the Airtable record to a Google Docs template with merge fields. The template already has my margin rule baked in: cost plus 38 percent, rounded to the nearest dollar, with a minimum order value of 350. It exports to PDF and drops the file into a Google Drive folder named by the quote ID.

**5. Delivery.** The same Zap emails the PDF to the customer with a pre-written message and a Calendly link for a 15-minute review call if they want to adjust anything.

Measured result: quote turnaround went from roughly two hours to about eight minutes of my time, and most of that eight minutes is reading the request before I trust it. Conversion didn't drop. If anything, faster replies pulled in leads that were comparison-shopping.

**The honest limitation.** This works for standard items in my price tables. The moment a request involves custom dye sublimation, unusual placements, or a supplier I haven't vetted, the automation still fires and produces a number, and that number will be wrong. I added a manual-review flag in Typeform for "anything not in the standard list," and those route to my inbox instead of the pipeline. Ignoring that flag once cost me a 1,200-dollar margin miss on a rush order, so I treat it as load-bearing.

If you build this, my advice is to start with the intake form and the margin rule. Everything else is plumbing you can swap later.
