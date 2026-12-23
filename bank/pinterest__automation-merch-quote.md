# Automation merch quote

# How I Automated Merch Quotes for Custom Orders

I used to lose the first hour of every morning to quote requests. A customer would ask for 24 embroidered hoodies, another would want 50 screen-printed tees, and I’d open three tabs, check supplier pricing, guess at freight, then type the same email format again. The numbers weren’t hard, but the repetition was. Now the routine quotes take about 90 seconds, and I spend my time on the orders that actually need judgment.

This is the workflow I use for custom merchandise quotes. It is not a full CRM replacement. It is a quoting layer that handles the predictable math and keeps me in the loop for anything weird.

## What I automated

A “merch quote” in my world has four parts:

1. Item cost
2. Decoration cost
3. Shipping estimate
4. Margin

Most requests are close enough to a standard formula that I can calculate them without opening a supplier portal. I keep a pricing table in Airtable with columns for blank cost, print or embroidery cost per placement, quantity breaks, packaging, and a default shipping band. The table is boring on purpose. If a price changes, I update one cell instead of rewriting a quote.

## The intake form

I use Tally for the request form because it is fast to edit and exports cleanly. The form asks for:

- Customer name and email
- Item type
- Quantity
- Print or embroidery placement
- Delivery ZIP code
- Turnaround preference
- Notes or artwork link

The ZIP code matters more than people think. I do not calculate exact freight for every quote, but I do sort customers into shipping bands: local, regional, and national. That single field removed most of my “wait, how much is shipping?” pauses.

## The Airtable base

The form feeds an Airtable base with three tables:

- **Requests**: one row per incoming quote
- **Pricing**: item, decoration, quantity break, and cost
- **Quotes**: generated estimate, status, and sent date

A formula in the Requests table pulls the right pricing row based on item and quantity. Another formula applies the shipping band. A third adds margin. I round the final number to a clean quote total, usually to the nearest five dollars, because quoting $187.43 feels less trustworthy than quoting $190.

## The automation

I run the workflow in Make. When a new Tally submission arrives, Make does four things:

1. Creates a new row in Airtable
2. Looks up the matching pricing rule
3. Writes the calculated quote into the Quotes table
4. Sends me a Slack message with a one-line summary

If the quote is under my review threshold, Make also creates a draft email in Gmail with the quote attached as a PDF. I review it, change anything that looks off, and send it.

The PDF comes from a Google Docs template. Make fills in customer name, item, quantity, total, and a short terms block. I keep the template plain. A fancy quote template can wait; a correct quote cannot.

## The review threshold

This is the part I would not skip. I set a simple rule: any quote over a certain dollar amount, any rush request, and any order with artwork I have not seen goes to manual review. The automation still prepares the draft, but it does not send it.

That rule exists because automation is good at repeating a formula and bad at reading between the lines. A customer might write “need these for a launch next Friday” and forget to select rush turnaround. The form says standard. The note says otherwise. A human catches that. A formula does not.

## Results I actually track

I track three numbers:

- **Time per routine quote**: about 90 seconds now, down from roughly 8 minutes
- **Manual edits before sending**: about 30% of drafts need at least one change
- **Quote-to-order conversion**: roughly unchanged, which I consider a win because faster quotes did not make customers less serious

The biggest improvement is not speed. It is consistency. Every routine quote now uses the same margin, the same shipping logic, and the same terms. That makes monthly revenue easier to understand because the inputs are stable.

## My honest limitation

The workflow breaks when the order is not
