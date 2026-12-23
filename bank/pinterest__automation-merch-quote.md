# Automation merch quote

# How I Automated Merch Quote Requests and Cut Response Time by 80%

I run a small print-on-demand shop that sells about 140 custom orders a month. For two years, every quote request landed in my inbox as a freeform email. "Hey, can I get 50 hoodies with our logo, sizes S-XL, in navy?" Then I'd reply with questions, wait for answers, manually price it in a spreadsheet, and send a quote. Average turnaround: 3.5 days. Half those prospects ghosted.

I automated the intake and pricing end-to-end. Here's the exact stack and what it actually cost me.

## The Form That Replaced Email

I built a single Google Form with seven fields:

1. Product type (dropdown: tee, hoodie, mug, tote, cap)
2. Quantity (number)
3. Decoration method (screen print, DTG, embroidery)
4. Number of print locations
5. Ink colors (1–4)
6. Sizes needed (checkboxes)
7. Ship-to ZIP

The form auto-populates a Google Sheet via the built-in response link. No Zapier needed for this part. I added a "rush order" checkbox that flags the row red if checked.

## The Pricing Sheet

This is where the real work lives. One tab called "Pricing Engine" with these columns:

- **Base cost**: pulled from supplier price lists I maintain manually (updated quarterly)
- **Decoration multiplier**: screen print = base × 0.40 per location, DTG = flat $3.50 per piece, embroidery = $2.25 per 1,000 stitches estimated
- **Quantity tier**: 1–24 (full price), 25–49 (12% off), 50–99 (18% off), 100+ (25% off)
- **Shipping estimate**: based on ZIP zone and weight, using a lookup table I built from UPS ground rates
- **Margin**: I target 38% on merchandise, 22% on shipping (I don't mark up shipping aggressively; customers notice)

One formula ties it together. The quote total auto-calculates the moment the form row appears. I use `=IFERROR(...)` on every formula so a missing field shows "NEEDS INFO" instead of breaking the sheet.

## The Email Automation

I use a Google Apps Script that runs every 15 minutes. When a new row appears with status "PENDING," it:

1. Generates a PDF quote from a Google Doc template (customer name, itemized breakdown, 15-day validity)
2. Emails the PDF to the customer with a subject line: "Your quote for [quantity] [product] — [business name]"
3. CCs me
4. Changes the row status to "SENT"
5. Logs timestamp in a "sent" column

The script is about 60 lines. I wrote it with ChatGPT's help in an afternoon. The one thing I had to fix manually: the PDF template kept breaking when product names had commas. I wrapped the product name in quotes in the merge field.

## What Actually Changed

- Quote turnaround dropped from 3.5 days to under 4 hours (most go out in 12 minutes)
- Close rate went from 31% to 54% — I think because quotes arrived while the buyer was still in decision mode
- I spend about 2 hours a week maintaining price lists and answering edge-case emails
- The "rush" flag caught 11 orders in the first quarter that I would have missed

## The Honest Limitation

This works for standard products with defined SKUs. It breaks down for complex custom work — anything requiring design proofs, Pantone matching, or unusual substrates. I still handle those manually, and they represent about 15% of my revenue. I also tried automating follow-up emails at day 3 and day 7, but the open rates were terrible (under 8%) and a couple of customers found them annoying. I turned follow-ups off and instead send one manual check-in when a quote hits day 5 unsold. That single touch converts better than the automated sequence ever did.

## What I'd Tell Someone Starting Out

Start with the form and the pricing sheet. Don't touch email automation until you've processed 30 quotes through the manual version and verified your formulas don't break. I caught two pricing errors in my first month of manual testing that would have cost me real money if automated. Also: keep your margin visible on every quote line. Customers rarely push back on transparent pricing. They push back on vague pricing.

The whole system took me about 12 hours to build and costs nothing beyond my existing Google Workspace subscription. It is not fancy. It is a spreadsheet with a script. But it runs every day without me, and that is the point.
