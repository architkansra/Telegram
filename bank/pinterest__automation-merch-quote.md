# Automation merch quote

# Automating Merch Quotes: From 20-Minute Manual Replies to Instant Pricing

I run a small custom merch shop that does print-on-demand apparel, stickers, and promo items for local businesses and online creators. For the first year, every quote request came in through Instagram DMs or email, and I typed each one out by hand. A single quote for 50 hoodies with a two-color front print and a back pocket print meant checking the blank cost, the print cost, the size breakdown, shipping, and my margin. Roughly 20 minutes per quote, and half the people never replied. That math hurt.

So I built a quoting system that now handles about 80% of requests without me touching them. Here's exactly how it works and what it costs.

## The manual process I was replacing

Before automation, a quote request looked like this:

1. Customer DMs: "How much for 100 tees, 2-color front?"
2. I ask for sizes, colors, delivery location.
3. They reply three hours later.
4. I open a spreadsheet, look up blank costs, add print cost, add shipping estimate, add 40% margin.
5. I type it back. Total time: 15-25 minutes.

I was spending 8-10 hours a week just quoting, and my close rate on those quotes was maybe 30%. I was essentially doing free labor for tire-kickers.

## The tool stack I landed on

I tested three approaches before settling. Here's what actually stuck.

**Form + calculator combo.** I replaced DMs with a structured quote form embedded on my site. Fields: product type (dropdown), quantity (number), colors (dropdown), print locations (checkboxes), zip code for shipping. The form feeds a Google Sheet that runs the math.

The sheet itself is simple. Column A is blank cost per unit (I update this monthly from my supplier price list). Column B is print cost per location per color. Column C is a quantity discount tier (1-24 = full price, 25-99 = 10% off, 100+ = 18% off). Column D is shipping, pulled from a USPS flat-rate lookup table I built from their published rates. Column E multiplies it all and adds my margin.

**Automation layer.** I use Zapier to connect the form submission to the sheet, then to Gmail. When someone submits, Zapier runs a formula lookup in the sheet, formats a quote email, and sends it within about 90 seconds. I get a BCC so I can review.

**The one manual piece I kept.** Orders over 500 units or anything involving custom dye-sublimation still come to me. The pricing on those is too variable and the relationships too valuable to automate.

## The actual numbers after 90 days

- Quote turnaround: from ~20 minutes to under 2 minutes (mostly the automated reply).
- Close rate on automated quotes: about 42%, up from 30%. I think the speed matters — people quote-shop, and the first reply usually wins.
- Time saved: roughly 6 hours a week, which I redirected into sample development and outreach.
- Cost: Zapier at $29/month, form hosting at $15/month. Total $44/month. It paid for itself in the first week.

## The mistake I made first

My first version of the calculator used flat shipping estimates — $8 per order regardless of size. That underpriced heavy hoodie orders by $15-30 each and I ate the difference on four orders before I caught it. The lookup table fixed it, but the lesson stuck: every automated number needs a real-world check before it goes live.

## The honest limitation

Automated quotes can't read tone or intent. A customer asking about 50 tees for a wedding and a customer asking about 50 tees for a resale business get the same email, and they shouldn't. I added a single free-text field — "tell us what this is for" — and I manually review any quote where that field is filled out. It adds maybe 20 minutes a week back, but the conversion on those personalized replies is noticeably higher, and it keeps the system honest.

## If you're starting from scratch

Don't automate quoting until you've done at least 30 manual quotes. You need to know your real cost structure before you encode it. Once you do, start with a simple spreadsheet calculator, then add the form, then add the automation. Skipping straight to a polished tool without knowing your numbers will just automate your mistakes faster.
