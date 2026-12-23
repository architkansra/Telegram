# Automation merch quote

# How I Automated Merch Quotes and Cut Response Time to Under 3 Minutes

I run a small custom merch business — shirts, hoodies, mugs, the usual. For the first two years, every quote was a manual spreadsheet dance: client describes what they want, I look up blank costs, calculate print fees, add margin, format an email, send. Average time per quote was about 18 minutes. I was losing orders to competitors who replied faster.

So I automated the quoting pipeline. Here's the exact setup, what it cost, and the one trade-off I still live with.

## The Stack

- **Airtable** as the single source of truth for blank costs, print method pricing, and margin rules
- **Typeform** for client intake (item, quantity, colors, print locations, deadline)
- **Zapier** to glue intake → Airtable lookup → quote generation
- **PandaDoc** to send a branded, signable quote PDF
- **Slack** notification to me for any quote over $500 so I can review before it goes out

Total monthly cost: $68. Airtable Pro at $20, Typeform at $25, Zapier at $19.99, PandaDoc at $3, essentially free on their lowest tier.

## The Airtable Schema

Three tables matter:

1. **Blanks** — SKU, supplier, cost per unit at tier breaks (1–11, 12–24, 25–49, 50+), lead time
2. **Print Methods** — screen print, DTG, embroidery, DTF; setup fee, per-unit cost, color-count multiplier, minimum quantity
3. **Margin Rules** — a simple lookup: under $100 order = 2.5x markup, $100–$500 = 2.2x, over $500 = 2.0x

The magic is a single formula column in Blanks that calculates total blank cost given quantity. Zapier passes quantity from Typeform, Airtable returns the tiered cost, then a second Zap step calculates print cost based on locations and colors, then applies margin.

## The Zap Flow

1. New Typeform submission → create Airtable record in "Quotes" table
2. Lookup Blanks and Print Methods by the item/method the client selected
3. Run a Code step (Python) that calculates: blank cost + print cost + setup fees, then applies margin rule based on order total
4. Generate a PandaDoc document from a template, populated with line items, total, and validity date (7 days)
5. Send to client email automatically
6. Post summary to my Slack channel

End to end: about 2 minutes 40 seconds from form submission to quote in inbox.

## Intake Form Design

This mattered more than I expected. The form asks, in order:

- What item? (dropdown of 12 product types — not 40, I consolidated)
- Quantity? (number input, validated min 12)
- Print method? (radio, with one-line descriptions)
- Number of print locations? (1, 2, or full front/back)
- Colors per location? (1–4)
- Deadline? (dropdown: standard 10 business days, rush 5, super rush 3)
- Artwork ready? (yes/no — affects whether I flag for art fee)

I cut questions about "preferred brand" and "budget" because they added friction and I can ask those after the quote lands. Conversion on the form went from about 31% to 58% after trimming.

## The One Honest Limitation

The system handles 90% of standard orders cleanly. The 10% it breaks on are mixed-item orders — say 24 hoodies plus 48 tees plus 12 mugs, all with different print methods. My Airtable formula assumes one item type per quote. When someone submits a mixed cart, the Zap still fires and produces a quote, but it only prices the first item. I catch these manually because I added a Zapier filter: if the Typeform "item count" field is greater than 1, skip auto-send and route to a Slack "manual review" channel instead.

That's the trade-off. Building true multi-line quoting would require a more complex data model and probably a custom app. For my volume — roughly 60 quotes a month, of which maybe 6 are mixed — manual handling on those is cheaper than engineering the fix. I revisit it every quarter. So far, the threshold hasn't justified the build.

## Results After Three Months

- Average quote turnaround: 18 minutes → 2 minutes 40 seconds
- Quote-to-order conversion: 22% → 34%
- Time spent quoting per week: ~6 hours → ~45 minutes
- First-order clients who mentioned "fast response" in feedback: roughly 40%

The conversion bump surprised me most. I expected speed to help; I didn't expect it to be the single biggest lever. Clients apparently interpret fast, clean quotes as competence.

## If You're Starting From Scratch

Don't automate first. Run 30 manual quotes, log every field you actually use, and note which questions clients hesitate on. That becomes your form. Then build the Airtable model around real data, not assumed data. The biggest mistake I see people make is automating a process they haven't done enough times to understand.
