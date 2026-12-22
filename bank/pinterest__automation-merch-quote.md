# Automation merch quote

# How I Automated My Merch Quote Process (And Cut Quote Time by 70%)

Last spring I was spending entire afternoons chasing down merchandise quotes for client swag orders. Embroidered hats, screen-printed tees, enamel pins — each vendor wanted a different form, a different spreadsheet, a different email thread. I tracked 14 active RFQs in a single week and missed two deadlines because quotes came back too late to revise.

So I rebuilt the whole thing. Here's what actually worked.

## The Stack I Settled On

I run everything through three tools chained together:

- **Google Forms** (free) — one intake form clients fill out with quantity, item type, colors, print location, deadline
- **Make.com** (Core plan, ~$9/mo) — routes the form submission to vendors and logs everything
- **Airtable** (Plus plan, ~$10/mo) — central quote tracker with vendor comparison views

Total monthly cost: roughly $19. Saved me about 6 hours per week.

## The Workflow Step by Step

**Step 1: Standardize the intake.** I built one form with conditional logic. If someone selects "embroidery," it asks for stitch count and thread colors. If "screen print," it asks for print colors and PMS codes. This alone eliminated 80% of back-and-forth emails.

**Step 2: Auto-route to vendors.** Make.com takes the form payload and fires it to a webhook. I have three vendor groups tagged by product type — apparel, hard goods, paper goods. Each group gets the spec sheet as a structured email with a reply-by date baked in.

**Step 3: Log replies automatically.** Vendors reply to a dedicated email alias. Make.com parses replies using a simple regex on subject lines (I ask vendors to include "QUOTE-" plus my form ID). Pricing, MOQ, and lead time get dropped into Airtable rows.

**Step 4: Compare side by side.** Airtable's grid view groups by item, then sorts by unit price. I added a formula column calculating total landed cost including setup fees.

## The Numbers After Three Months

- Average quote turnaround dropped from 4.2 days to 1.3 days
- I could handle 3x the RFQ volume with the same hours
- Missed-deadline incidents: zero

## The Honest Limitation

Vendors hate forms. About 30% of my smaller suppliers ignored the structured email and just replied with a PDF quote or a phone call. I ended up writing a 10-minute manual entry step to log those stragglers into Airtable. It's not fully hands-off — maybe 85% automated. If your vendor base is mostly small shops, expect to babysit the last mile.
