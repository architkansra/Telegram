# Automation merch quote

# Automating Merch Quotes: From Manual Spreadsheets to Instant Estimates

I used to spend the first hour of every Monday morning replying to quote requests for custom merch. Someone would email asking for "50 hoodies with a 3-color logo, what's the price?" and I'd open three tabs, cross-reference my supplier sheet, add up setup fees, apply tier discounts, and type a reply. By the time I sent it, the lead had already messaged two other shops.

That bottleneck is what pushed me to automate the quoting process. Not the production — just the estimate. Here's how I built it, what I use, and where it still bites me.

## The core problem: quotes are arithmetic, not judgment

Most merch quotes follow the same formula: base cost per unit × quantity, plus decoration cost (screen print, embroidery, DTF, etc.), plus setup fees, plus shipping estimate, plus your margin. The variables are item count, garment type, decoration method, color count, and quantity tier. None of that requires human creativity. It requires a spreadsheet that talks to your storefront.

The first version I built was a Google Sheet with lookup tables. Item SKUs in column A, blank garment cost in column B, print cost per color in column C, setup fee in column D. A formula multiplied everything out and returned a total. It worked for about a month. Then someone asked for a quote on 200 hats with embroidery on the front and back, and my sheet had no column for multi-location decoration. I patched it. Then someone wanted mixed sizes. Then rush turnaround. Each edge case broke the sheet and required manual override, which defeated the purpose.

## What I actually use now

I moved the logic out of spreadsheets and into a quoting engine. The setup I landed on:

- **Product catalog** stored in Airtable with one row per SKU. Fields: blank cost, available decoration methods, max color count, MOQ, weight for shipping.
- **Quote form** built in Typeform, embedded on my site. Collects: item, quantity, decoration type, number of colors, locations, rush flag, zip code.
- **Automation layer** via Make.com (Integromat). When Typeform submits, Make looks up the SKU in Airtable, applies tier pricing rules, calculates shipping via a USPS API call using the zip code, and generates a PDF quote using a templated Google Doc.
- **Delivery** through an automated email with the PDF attached and a "reply to approve" CTA.

Total build time: about six hours over a weekend. Monthly cost: roughly $20 for Typeform, $15 for Make, plus Airtable free tier. The USPS API is free.

## The pricing tiers I settled on

This took more iteration than the automation itself. My final tier structure:

- 1–24 units: full price, $35 setup fee per location
- 25–99 units: 10% off garment cost, $25 setup
- 100–249 units: 18% off garment cost, $15 setup
- 250+: 25% off garment cost, setup waived

Decoration cost scales per color for screen print (roughly $0.80–$1.40 per color per unit depending on complexity) and flat per location for embroidery (about $4–$7 per unit). DTF runs $2.50–$3.50 per unit flat, which simplifies quoting dramatically — that's why I push clients toward it for small orders.

Shipping estimate uses dimensional weight from the garment weight field plus a flat $4 handling charge. It's not exact, but it's within $3–$5 of actual cost, which is close enough for a quote.

## The honest limitation

The system still fails on three things. First, clients who want mixed items in one quote — say 30 hoodies and 50 tees — get two separate quotes because my engine prices per line item. I could build a combined-quote generator, but the edge cases (different decoration methods per item, split shipping) get messy fast, and I've chosen to just handle those manually. About 15% of my quotes still get human touch.

Second, the rush-turnaround multiplier (1.35×) is applied uniformly, but rush jobs sometimes require expedited shipping that I can't predict from a zip code alone. I've eaten that difference a few times.

Third, and this is the big one: the quote is only as good as my supplier cost data. When my blank supplier raises prices — which happens two or three times a year — I have to update Airtable before the quotes go out wrong. There's no automatic sync. I've been burned once by sending a quote based on stale cost data. Now I calendar a monthly cost audit.

## The result

Quote response time went from 4–8 hours to under 90 seconds. Close rate on quotes went up noticeably — I don't have exact before/after numbers, but I'd estimate roughly 30–40% improvement, mostly because faster response captures leads before they shop around. The bigger win was psychological: I stopped dreading the Monday morning inbox.

If you're running a small merch operation and spending more than 30 minutes a day on quoting, this is worth a weekend to build. Start with the spreadsheet version, find where it breaks, then automate only the parts that actually slow you down. Don't automate the weird 15% — just accept the manual handling and price it into your margin.
