# Automation merch quote

# How I Automated Merch Quotes to Cut 6 Hours of Manual Pricing Each Week

Manual merch quoting used to eat my Tuesday and Thursday mornings. A client would email asking for 500 custom hoodies, 200 tote bags, and 1,000 stickers, and I'd spend the next two hours bouncing between supplier portals, building spreadsheets, and chasing down tiered pricing. Now it takes about 12 minutes end to end.

Here's the system I built.

## The Stack

I run everything through three tools:

- **Google Sheets** as the quote database and template engine
- **Make.com** (formerly Integromat) as the automation glue
- **Printful's API** for live product pricing, with two backup suppliers' static price CSVs as fallback

No custom code. The whole flow is visual drag-and-drop scenarios in Make.

## Step 1: A Single Intake Form

I built a Google Form that captures the six fields I actually need: product type, quantity, color count, size range, decoration method (DTG, screen print, embroidery), and shipping destination. Clients fill it out, or I fill it on a call. The responses land in a sheet called "Inbox."

Every row also gets a timestamp and a unique quote ID like `Q-1042`. That ID matters later for versioning.

## Step 2: Live Price Pull From the API

Make watches the Inbox sheet for new rows. When one appears, it triggers a scenario that:

1. Reads the product type and maps it to a Printful catalog product ID (stored in a lookup table in Sheets)
2. Calls Printful's pricing endpoint with the quantity and variant
3. Parses the response, pulling base cost, print cost, and shipping estimate
4. Writes all three into a "Price Raw" sheet

The API call usually returns in under 2 seconds. I set a 10-second timeout and a fallback branch: if it fails, Make reads from a cached CSV of my top 20 most-quoted items instead. That cache gets refreshed weekly by a separate scenario that re-pulls all base prices.

## Step 3: Tiered Margin Logic

This is where the real work was. I encode my margin rules directly in the spreadsheet with nested IF formulas:

- Under 100 units: cost × 1.65
- 100–499 units: cost × 1.50
- 500–999 units: cost × 1.40
- 1,000+: cost × 1.32

Shipping gets a flat 12% markup. Rush fees are a manual add-on column I fill by hand, because they're irregular and I don't trust automation to judge urgency well.

The quoted price lands in a "Quote Output" sheet, formatted with my branding header, payment terms, and expiration line (I quote 14 days out on everything).

## Step 4: Delivery and Tracking

Make then generates a PDF using Google Docs' mail-merge feature, saves it to a Drive folder named by quote ID, and emails it to the client with a personalized subject line. A second email goes to me with the full breakdown so I can sanity-check before the client sees anything.

I also added a follow-up scenario: if the quote isn't marked "accepted" in my pipeline sheet within 7 days, I get a reminder nudge email. That single addition recovered about $3,400 in deals last quarter that I would have forgotten about.

## The Honest Trade-Off

The system handles about 80% of quotes perfectly. The other 20% break when a client asks for something the form doesn't capture well — like mixed decoration methods on the same garment, or a custom dye lot. For those, I still build the quote by hand and paste the result into the tracker. Trying to automate the edge cases made the whole flow brittle, so I stopped. The 80% automation freed up enough time that the manual 20% feels reasonable again.

## Numbers After Six Months

- Average quote time: 12 minutes (down from 47)
- Quotes sent per week: 28 (up from 9)
- Close rate: unchanged at ~31%, which tells me the speed didn't hurt quality

If you're doing even 10 merch quotes a week by hand, the setup pays for itself in the first month. Make's free tier covers most of what I do; I pay $16/month for the higher scenario limit.
