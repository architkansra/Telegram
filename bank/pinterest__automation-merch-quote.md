# Automation merch quote

# How I Cut Merch Quote Time from Two Days to Twenty Minutes

I run a small custom merchandise shop. For years, quoting was the single biggest time sink in my week. A customer would email asking for 150 embroidered polos with a two-color logo, and I'd spend the better part of an afternoon pulling blank prices, calculating stitch counts, adding embroidery fees, comparing decoration methods, and formatting a PDF. Then they'd reply with "what if we drop to 100?" and I'd start over.

Last year I finally automated the quoting side of my business. It wasn't a single magic app — it was a stack of three tools and a set of pricing rules I wrote once and stopped editing every time. Here's the actual setup, what it cost me, and where it still breaks.

## The Stack I Actually Use

**1. A rules-based quoting engine built in Airtable.** I tried three dedicated quoting tools first. Two were built for promotional products distributors and priced like enterprise software ($400+ a month). One was cheap but forced me into its vendor catalog, which didn't match the blanks I actually source. So I built my own in Airtable with a Pro plan at $20/month.

The base has five tables: Products, Decoration Methods, Pricing Tiers, Customers, and Quotes. The magic lives in a formula column that calculates unit price from quantity breaks. Embroidery is priced by stitch count buckets (under 5k stitches, 5-10k, 10-15k), screen print by color count and location, heat transfer by size. Each blank has a cost field I update monthly when supplier prices shift.

**2. A form front-end.** I use Softr to turn the Airtable base into a customer-facing quote request form. Customers pick product, quantity, decoration method, upload a logo, and pick a delivery date. The form feeds directly into the Quotes table. Softr runs about $49/month on the plan I need.

**3. Automated PDF generation.** When a quote row hits "ready to send" status, a Make.com scenario triggers. Make grabs the row data, sends it to DocuPilot (a template-based document generator, $29/month), which fills a branded quote template and emails the PDF back to me and the customer. Total round trip from form submission to customer inbox: about 90 seconds, most of which is me glancing at the quote before approving.

## The Pricing Rules That Made It Possible

Automation fails without consistent inputs. Before I built anything, I spent a weekend writing down every pricing decision I'd been making in my head:

- Quantity breaks at 24, 48, 72, 144, 288 units
- Embroidery stitch count estimated from logo dimensions (I use a rough formula: width in inches × height in inches × 800 stitches for a typical logo density, capped at 15k)
- Rush fee of 25% for orders under 10 business days
- Setup fee of $45 per screen print color, waived over 144 units
- Shipping estimated from weight brackets, not actual carrier API calls

That last one is the trade-off. I don't pull live shipping rates because carrier APIs add latency and another failure point. I estimate shipping into three weight brackets and absorb the variance. Over a quarter, I'm within $200 of actual shipping costs across all orders — acceptable for the simplicity.

## Where It Still Breaks

Two honest limitations. First, complex mixed orders — say a customer wants 50 polos embroidered and 100 hats screen printed in one quote — still need manual handling. My system quotes one decoration method per quote. I could build a line-item version but haven't; mixed orders are maybe 15% of my business, and I handle them by hand in about 20 minutes each.

Second, the stitch count estimate is wrong about 10% of the time, usually on logos with heavy fills or tiny text. When the actual digitized file comes back higher than estimate, I eat the difference unless it's over $30, in which case I email the customer with a revised quote before production starts. This happens maybe twice a month.

## What I'd Tell Someone Starting Today

Start with the pricing rules before touching any tool. Write down every "it depends" decision you make when quoting. If you can't express it as a number or a condition, you can't automate it. I spent two weeks on rules and three days on the build. Most people do it backwards and end up with a beautiful system that can't quote a real order.

Total monthly cost: about $98 for Airtable, Softr, Make, and DocuPilot. Time saved: roughly 12 hours a week. The system paid for itself in the first month, but only because I already had steady inbound quote requests to feed it. If you're getting fewer than 20 quote requests a month, the math doesn't work yet — stick with a spreadsheet and revisit when volume grows.
