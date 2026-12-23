# Automation merch quote

# How I Automated Merch Quotes and Stopped Losing 6 Hours a Week to Email Math

I sell custom merchandise through a Shopify store backed by a local print shop. For the first eighteen months, every quote went through me. A customer would DM on Instagram, email the shop, or fill out the contact form, and I'd reply with a price, production timeline, and shipping estimate. The math wasn't hard—unit cost plus margin plus shipping—but doing it forty to sixty times a week across cotton tees, embroidered hats, tote bags, and hoodies ate roughly six hours I should have spent on design and marketing.

The fix wasn't a single app. It was a small pipeline I built over two weekends using tools I already paid for: Typeform, Google Sheets, Zapier, and Shopify. Here's the exact setup.

## The Intake Form

I moved every quote request into one Typeform with six fields: product type (dropdown of ten items), quantity, print method (screen print, DTG, embroidery, or sublimation), color count for screen print, delivery ZIP code, and a file upload for artwork. The form auto-calculates a rough price using Typeform's logic jump feature, but I keep that number hidden—the real math happens downstream.

Key detail: I added a "rush order" toggle with a 25% surcharge. Rush jobs used to slip through as standard quotes, and I'd lose money on overtime at the print shop.

## The Spreadsheet Engine

Every submission pushes into a Google Sheet via Zapier. The sheet has four tabs:

1. **Raw Intake** — untouched form data.
2. **Pricing Matrix** — unit costs by product and quantity tier. Screen-printed tees drop from $9.20/unit at 24 pieces to $5.40/unit at 500. Embroidered hats hold at $11.50 across tiers but get a $2.00 digitizing fee per logo. I update this tab monthly when the print shop sends revised rates.
3. **Quote Log** — the customer-facing output: itemized line items, subtotal, shipping (calculated from a USPS zone lookup I maintain manually), rush surcharge if applicable, total, and a 14-day expiration date.
4. **Margin Check** — a simple column that flags any quote under 35% gross margin in red. That flag caught two errors in the first month where I'd miskeyed a quantity tier.

## The Automation Flow

Zapier handles four steps on every new row:

1. Zapier pulls the matching unit cost from the Pricing Matrix using a lookup (I use Zapier's built-in lookup table action).
2. It calculates the total and writes a formatted quote to the Quote Log tab.
3. It generates a PDF via DocuSign's document generation feature (I already had a DocuSign account for wholesale contracts) and emails it to the customer with a subject line like "Your Merch Quote — [Product] x [Qty]."
4. It creates a Shopify draft order with the quoted line items and a 14-day hold, so if the customer replies "yes" I just convert the draft to a live order in two clicks.

Total build time: about twelve hours spread across two weekends. Ongoing maintenance: thirty minutes a month to update the pricing matrix.

## The Honest Trade-off

The system breaks down on custom complexity. A customer who wants two-color printing on the front, one-color on the back, plus a woven label, plus a poly mailer instead of a box—that doesn't fit my ten-product dropdown. Those still come to my inbox, and I quote them manually. Roughly 15% of requests land in that bucket. I considered adding conditional logic to the form to handle edge cases, but the branching got so deep it was harder to maintain than just handling exceptions by hand. For now, I let the simple 85% flow through automated and keep the messy 15% in my queue.

The other limitation: shipping estimates are only as good as my zone lookup table. I update it quarterly, but fuel surcharges and dimensional-weight changes from carriers mean some quotes come in a dollar or two off on shipping. I eat the difference if I'm under, and I credit the customer if I'm over. It averages out.

## Results After Four Months

- Quote turnaround dropped from 4-8 hours (my response time) to under two minutes (automated).
- I recovered roughly 6 hours per week, which I redirected into a second Instagram content day and a new product line of tote bags.
- Quote-to-order conversion went from ~22% to ~31%, which I attribute to the instant response—customers get the number while they're still excited.
- Zero lost quotes from DMs going to voicemail or email threads getting buried.

If you're quoting custom merch by hand, start with the intake form. Even if you don't automate the math, forcing every request into the same six fields eliminates 80% of the back-and-forth.
