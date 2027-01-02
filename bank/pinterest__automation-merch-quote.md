# Automation merch quote

# Automating Merch Quotes: My Setup for Getting Supplier Prices in Under 10 Minutes

I sell print-on-demand and bulk merch through a small Shopify store, and the part that used to eat my evenings was requesting quotes. Emailing three suppliers, waiting two days, comparing line items, chasing the one who didn't reply. I rebuilt the whole thing into a form-based flow that now takes me about eight minutes per product line.

Here's the system.

## The problem I was solving

Manual quoting was inconsistent. One supplier wanted quantity, color count, and garment type in an email. Another wanted a spreadsheet. A third wanted me to fill out their web form with 40 fields. I was copy-pasting the same six data points into three different formats, and I was still missing something half the time. Turnaround was 48 to 72 hours, and the quotes came back in different currencies and tax treatments, so comparison was a mess.

## The stack I landed on

I didn't want a heavy CRM. I wanted something I could run from my phone. The pieces:

- **Typeform** for the intake. One form, eight questions: product type, garment brand/model, quantity, print method, print locations, colors, ship-to ZIP, and notes. Conditional logic skips questions that don't apply (no color count needed for embroidery).
- **Zapier** with two zaps. Zap one sends the submission to a Google Sheet row and emails a formatted quote request to my supplier list. Zap two triggers when a supplier replies to a tagged inbox thread.
- **Gmail labels** with three tags: `quote-pending`, `quote-received`, `quote-dead`. Suppliers reply to a dedicated alias so the thread stays clean.
- **Google Sheets** as the comparison table. Columns: supplier, unit cost, setup fee, freight, landed per unit, lead time, notes. I sort by landed per unit.
- **Loom** for the one-off complex jobs. Sometimes a 40-second screen recording of the art file plus the spreadsheet is clearer than a written spec, and suppliers price faster when they can see what they're quoting.

## The eight-minute flow

1. Fill the Typeform (2 minutes). I usually do this on my phone while looking at the art file.
2. Zapier formats and sends (automatic, ~30 seconds).
3. Suppliers reply within a few hours to a day. I tag replies as they come in.
4. I paste numbers into the sheet (3 minutes). I only enter landed cost, not every line item.
5. I send the customer the quote with a 15% markup on landed cost, plus freight passed through (3 minutes).

The first week I ran this, turnaround dropped from three days to under 24 hours because suppliers got a clean, complete spec every time.

## The one honest trade-off

This breaks down for rush jobs. If a customer needs something in five days, my supplier list can't move fast enough through email, and the form adds friction. For rush work I pick up the phone and call the one supplier I have a real relationship with, and I pay a rush premium that the automated flow doesn't capture. So the automation is really a tool for standard turnaround quotes, not for emergencies. I keep a separate cell in the sheet labeled "rush call" so I don't forget that option exists.

## Numbers that matter

- Quote request time: 8 minutes average, down from ~45 minutes of email drafting.
- Supplier response rate: went from about 60% to roughly 90%, because the spec is complete on first send.
- Cost per quote: Typeform $25/mo, Zapier $19.99/mo, Loom free tier. Total under $45/month for a tool that saves me several hours weekly.

## What I'd change

I'd add a second Zap that pings me in Slack when a supplier replies, so I'm not refreshing Gmail. I haven't, because the volume doesn't justify it yet. If I ever cross 20 quote requests a week, that's the next upgrade.
