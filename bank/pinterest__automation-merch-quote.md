# Automation merch quote

# Automating Merch Quotes: My Repeatable Setup for Custom Apparel

I used to spend most of a quoting afternoon re-entering the same numbers for tees, hoodies, and tote bags. The client changed quantity, colors, or shipping destination, and I rebuilt the quote from scratch. My fix was not a fancy app. It was one standardized intake form, one calculation sheet, and one quote template that only changes when the inputs change.

## The Inputs I Standardize First

I do not automate a messy process. I lock down the variables before anything else:

- Product family: tee, hoodie, tote, hat, or hard good
- Quantity tier: 24-47, 48-95, 96-287, or 288+
- Blank cost from my vendor price list
- Decoration method: screen print, embroidery, or heat transfer
- Decoration complexity: color count or stitch count
- Packaging: polybag, fold, or retail pack
- Shipping zone: contiguous US, Alaska/Hawaii, or Canada
- Margin target: 42% on apparel, 35% on hard goods

The intake form has seven required fields. If a field is missing, the quote does not generate. That single rule removed most of my back-and-forth emails.

## The Tool Stack I Actually Use

My stack is deliberately boring:

1. **Airtable form** collects the request.
2. **Zapier** creates a new row in **Google Sheets**.
3. **Google Sheets** runs the cost and margin formulas.
4. **Google Docs** merges the approved numbers into a quote template.
5. **Apps Script** exports the merged doc as a PDF and saves it to a shared folder.

No custom database. No developer hours. The whole setup took me about six hours to build and one weekend to test with fake orders.

## The Cost Formula

My sheet calculates like this:

`unit cost = blank + decoration + packaging + freight estimate`

Then:

`quoted unit price = unit cost / (1 - margin target)`

Then:

`quote total = quoted unit price x quantity + setup fee`

Concrete example for 72 hoodies with a two-color screen print:

- Blank hoodie: $11.40
- Two-color
