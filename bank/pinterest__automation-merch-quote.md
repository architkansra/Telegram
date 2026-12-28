# Automation merch quote

# How I Automate Merch Quotes Without Losing the Custom Touch

I quote a lot of small-batch merchandise: tees, hoodies, mugs, stickers, and tote bags. Doing every quote by hand ate up the part of the day that should have gone to design work, so I built a quote system that handles the boring math and still leaves room for judgment.

The system is simple: a client request form, a cost matrix, an automation scenario, and a quote template. It is not fancy, and it does not replace talking to the client. It just removes the 20 minutes I used to spend recalculating the same handful of numbers.

## The quote stack I use

- **Google Form** for intake
- **Google Sheets** for product costs, decoration costs, packaging, and freight rules
- **Make** for the automation scenario
- **Google Docs** for the quote template
- **Gmail** for delivery

The important part is the cost matrix. I keep one row per product and quantity tier. A 24-pack of a standard tee has a different blank cost than a 72-pack, and embroidery has a different setup logic than screen printing. If the matrix is sloppy, the automation just sends bad quotes faster.

## My pricing rules

I separate every quote into five buckets:

1. **Blank cost** — the garment or base item
2. **Decoration cost** — print location, stitch count, ink type, or transfer size
3. **Packaging** — poly mailers, boxes, hang tags, or inserts
4. **Freight** — inbound to me and outbound to the client
5. **Margin** — the part that keeps the business alive

For standard screen-printed tees, I use a 45% gross margin target. For embroidery, I use 50% because stitch-count surprises are common. For rush orders, I add a flat expedite fee instead of burying it in the unit price.

Here is a real example from my matrix:

- Blank tee at 24 units: $4.10 each
- Front print: $2.50 each
- Back print: $1.25 each
- Packaging: $0.35 each
- Outbound freight for 24 units: $18.00 total

Cost per unit before margin:

`$4.10 + $2.50 + $1.25 + $0.35 + $0.75 freight = $8.95`

At a 45% gross margin, the selling price is:

`$8.95 / (1 - 0.45) = $16.27 per unit`

For 24 units, that quote lands at about **$390.50** before tax and any rush fee.

## Step-by-step: how the automation works

### 1. Client fills out the intake form

The form asks for:

- Product type
- Quantity
- Print locations
- Ink or thread colors
- Garment color
- Ship-to ZIP code
- Deadline
- Artwork status

I keep it to one page. If the form gets too long, clients abandon it or guess.

### 2. The form writes a row in Google Sheets

Each submission becomes one row. That row is the single source of truth for the quote. I add columns for cost lookup, freight zone, margin rule, and quote status.

### 3. Make runs the pricing scenario

When a new
