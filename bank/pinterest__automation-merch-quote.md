# Automation merch quote

# Automating Merchandise Quotes: My Practical Setup

I run a small custom-merch operation, and quoting used to be the part of the day that quietly ate the most hours. A customer would ask for twenty hoodies in two colors, with left-chest and back prints, shipped to three different zip codes. I would open six tabs, check blanks, calculate print costs, estimate shipping, add margin, and type it all into an email. Multiply that by fifteen requests and the whole afternoon was gone.

I stopped doing it by hand. Here is the system I use now, with the exact pieces and the one place it still breaks.

## The intake

Everything starts in a single Google Form. I stopped accepting quote requests over DMs because half the information was always missing. The form has eight required fields:

1. Item type (tee, hoodie, tote, hat)
2. Blank brand preference, or "best value"
3. Quantity per size
4. Print locations (front, back, sleeve, none)
5. Print method (screen print, DTG, embroidery, or "recommend")
6. Number of ink colors per location
7. Destination zip code
8. Needed-by date, used only for rush flagging

The form feeds a Google Sheet. That sheet is the single source of truth; nothing else gets quoted.

## The cost layer

I keep a "Costs" tab with three lookup tables: blank costs by brand and size, print costs by method and color count, and shipping bands by zone and weight. Formulas pull the right numbers based on the intake row. Base cost equals blank plus print plus an average shipping estimate pulled from the shipping table.

My margin is not a guess. I use 38 percent on top of base cost, plus a flat $3 handling fee per order. The handling fee is the only thing I adjust; margin stays fixed so I am not renegotiating my own pricing every week.

## The automation layer

A Zapier zap watches the sheet. When a new row appears and the "cost complete" column is not blank, it does three things:

- Creates a draft quote document in Google Docs from a template with placeholders for item, quantity, price, and shipping note.
- Sends me a Slack message with the row link and the calculated total, so I can eyeball it.
- Emails the customer a plain-text quote with a single "reply to confirm" line.

The customer-facing email is intentionally boring. No graphics, no buttons, no countdown timers. It states the item, quantity, unit price, total, what is included, and what would change the price. That last line matters: it names the variables up front, so a customer who later wants an extra color knows the quote moves.

## The review step I kept

I do not let the automation send anything without a human pass. The Zap creates a draft and pings me; I open the doc, scan it, and hit send. That pass takes about ninety seconds per quote, and it is where I catch the rows that look right in the sheet but are wrong in reality.

## The numbers

Before this system, a batch of ten quotes took me roughly an hour and a half, most of it tab-switching and rechecking. Now the same batch takes about twenty minutes, and fifteen of those minutes are the review pass. The sheet does the math; I do the judgment.

## Where it still breaks

The honest limitation is rush shipping and unusual placements. My shipping table averages zones, but a bulky hoodie order to a remote zip code can be off by more than the entire handling fee. And if a customer wants a print location I have not priced, like a collar tag or a hem hit, the formula returns zero and the quote goes out wrong unless I catch it. I have considered adding a "custom location" flag that routes those rows to a separate manual queue, but I have not built it yet because those requests are rare and the review pass already catches them.

The trade-off I accept is this: the system is fast and consistent, but it is only as good as the lookup tables. Every time a supplier changes a blank price, I have to update one cell, and if I forget, every quote for that item is wrong until I notice. Automation did not remove the work; it moved it from quoting to maintenance. For me that is a good trade, because maintenance happens on my schedule and quoting did not.
