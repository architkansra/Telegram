# Automation merch quote

# How I Automated My Merch Quote Process (And Got 4 Hours Back Per Week)

Quotes were eating my evenings. A client emails asking for 200 custom hoodies with embroidery, I'd open three spreadsheets, look up blank costs from a supplier, calculate print pricing per location, add margin, format a PDF, and email it back. Twenty minutes minimum, often forty if the client wanted revisions. Multiply by 8-12 quotes a week and that's a part-time job I wasn't getting paid for.

Here's the system I built over two weekends that now handles 90% of that automatically.

## What I Automated (And What I Didn't)

The goal was never "no human involved." Merch quotes have too many variables — fabric quality, rush fees, freight, whether the logo actually fits on a sleeve. I targeted the repetitive middle layer: the math and the document generation.

Specifically, I automated:
- Blank cost lookup (I maintain a CSV of ~180 SKUs from three suppliers, updated monthly by hand)
- Print/decoration pricing (matrix: quantity tier × locations × method)
- Margin application (flat 35% for orders under $500, 28% above)
- PDF generation with my logo, terms, and a "valid for 14 days" line
- Email delivery with a Calendly link for kickoff calls

What stays manual: reviewing the final quote, adjusting for weird edge cases (oversized prints, non-standard blanks), and actually talking to the client.

## The Stack

Nothing fancy. I tried Zapier first and it worked for about three weeks before I hit task limits at $50/mo. Switched to n8n self-hosted on a $6/mo DigitalOcean droplet and haven't looked back.

The flow:
1. **Form trigger** — client fills out a Tally form (product, quantity, decoration type, colors, deadline). Tally is free for my volume.
2. **n8n webhook** receives the submission
3. **Code node** — JavaScript that does the pricing math. Pulls blank cost from my CSV (stored in n8n's static data, refreshed when suppliers update), applies the decoration matrix, computes margin, totals.
4. **PDF generation** — n8n calls Gotenberg (self-hosted, free) with an HTML template. Template uses Handlebars variables for client name, line items, totals.
5. **Email** — n8n sends via Gmail node with the PDF attached and a Calendly link in the body.
6. **Logging** — row appended to a Google Sheet for tracking conversion rate.

Total setup time: about 12 hours across two weekends. Ongoing maintenance: ~30 minutes a month updating the blank cost CSV.

## The Pricing Matrix (The Part That Actually Mattered)

The code node is only ~80 lines, but the matrix is what makes it accurate. My decoration pricing:

| Method | Setup Fee | Per-Piece (1-49) | Per-Piece (50-99) | Per-Piece (100+) |
|--------|-----------|------------------|-------------------|------------------|
| Screen print (1 color) | $45 | $3.20 | $2.40 | $1.80 |
| Screen print (2 color) | $65 | $4.10 | $3.10 | $2.40 |
| Embroidery (left chest) | $0 | $4.50 | $3.75 | $3.00 |
| DTF transfer | $0 | $5.00 | $4.25 | $3.50 |

Left chest embroidery has no setup fee because I pass through the digitizing cost separately as a one-time line item. Screen print setup covers screens. This distinction matters — I learned it the hard way when a client asked why their 50-piece reorder still had a $45 setup fee. Now the matrix is explicit.

Shipping is calculated as a flat estimate based on quantity: under 24 pieces, $18; 25-74, $35; 75+, $55. I eat the difference when actual freight is higher, which happens maybe once a quarter on heavy hoodie orders. I'd rather lose $15 occasionally than quote freight accurately on every quote.

## The Honest Limitation

The system breaks down on about 10% of quotes — anything with mixed decoration (screen print front, embroidery back, DTF sleeve), non-standard blanks, or rush turnaround under 10 business days. For those, I fall back to manual quoting using the same spreadsheets. The n8n flow just... doesn't trigger for them. The Tally form has a "complex order" checkbox that routes those submissions to a different webhook that just emails me a notification.

I also made the mistake of not versioning my pricing matrix early on. Changed the embroidery rate from $4.50 to $4.75 in the code, forgot to update the comment block, and quoted a client the old rate three weeks later because I'd reverted a branch. Now the matrix lives in a separate JSON file, version-controlled, and the code node reads it at runtime. If you take one thing from this: don't hardcode pricing in logic.

## Results

Quote turnaround dropped from ~2 days (me batching them every evening) to under 10 minutes. Close rate went from ~22% to ~31% — I attribute this to speed, not the quote itself. Clients who get a quote same-day convert more. The Calendly link in the email also caught 4-5 kickoff calls per month I would've otherwise played email tag to schedule.

The 4 hours/week came back. I spend it on actual design work, which is the part I'm actually good at.

## If You're Building This Yourself

Start with the form and the math. Get that working in a spreadsheet first — validate that your pricing matrix actually produces profitable quotes. Then automate the document generation. PDF templates are finicky; budget 3-4 hours just getting margins, fonts, and page breaks right in Gotenberg.

Don't automate the conversation. The quote is a sales tool, not a checkout. The Calendly link is the real conversion mechanism — the quote just gets them to click it.
