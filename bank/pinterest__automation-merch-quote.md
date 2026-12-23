# Automation merch quote

# How I Automated Merch Quotes and Cut Response Time From Days to Minutes

Six months ago, I was manually building quotes for every merchandise order. A client would email asking for 500 custom hoodies, and I'd open a spreadsheet, look up blank costs, calculate decoration fees, add shipping, format a PDF, and send it back. Sometimes that took 20 minutes. Sometimes it took two days because I forgot. I lost deals because faster competitors replied first.

Here's the system I built to automate most of it.

## The Problem With Manual Quoting

Manual quoting has three failure points. First, unit cost math gets inconsistent. I'd sometimes forget to factor in setup fees or use last month's blank price. Second, version control was chaos — quotes lived in email threads and I could never find the latest one. Third, the quoting itself wasn't the bottleneck; the data gathering was. I had to check four different supplier sites for blank costs, another for freight, and a third for decoration pricing.

The fix wasn't a fancy tool. It was a structured workflow with one source of truth.

## The Stack I Use

- **Google Sheets** as the pricing database (one tab per supplier)
- **Zapier** to connect the form to the sheet
- **Typeform** for client intake (embeds on my site)
- **PandaDoc** for quote delivery and e-signature
- **Google Apps Script** for the calculation logic

Total cost: about $45/month. You could do this with free tiers if your volume is low.

## Step 1: Build One Pricing Database

I created a Google Sheet called "Merch Pricing Master." Tabs:

1. **Blanks** — columns: Item ID, Supplier, Product, Size, Color, Unit Cost, MOQ, Lead Time
2. **Decoration** — Method (screen print, DTG, embroidery), Setup Fee, Per-Unit Cost, Min Qty
3. **Freight** — Zone, Carrier, Weight Bracket, Cost
4. **Clients** — Company, Contact, Email, Discount Tier

Every cost I'd ever quote lives here. When a supplier raises prices, I update one row. No more hunting through old emails.

## Step 2: Intake Form That Captures What You Need

I built a Typeform with these fields:

- Company name and email
- Product type (dropdown: tees, hoodies, hats, totes, etc.)
- Quantity
- Decoration method (screen print, embroidery, DTG, none)
- Number of print locations
- Color count
- Ship-to ZIP code
- Desired delivery date

The form is embedded on my site. When someone fills it out, Zapier triggers the next step.

## Step 3: The Calculation Engine

This is where Google Apps Script earns its keep. I wrote a script that runs when a new Typeform submission hits the pricing sheet. It does the following:

1. Looks up the blank cost from the Blanks tab based on product type and quantity (tiered pricing)
2. Adds decoration cost: setup fee + (per-unit × quantity × locations × color count multiplier)
3. Calculates freight by matching ZIP to zone, then matching weight bracket
4. Applies client discount tier if they exist in the Clients tab
5. Adds a standard 35% margin
6. Generates a quote number (format: MQ-YYYY-####, sequential)

The script writes the final numbers to a "Quotes" tab and flags any missing data (like a blank item not found) for manual review.

Here's the core calculation logic in simplified form:

```javascript
function calculateQuote(productType, quantity, decorationMethod, locations, colors, zip) {
  // Lookup blank cost
  const blankRow = blanksSheet.findRow(productType, quantity);
  const blankCost = blankRow.unitCost * quantity;
  
  // Decoration
  const decoRow = decoSheet.findRow(decorationMethod);
  const setupFee = decoRow.setupFee;
  const decoCost = (decoRow.perUnit * quantity * locations * (colors > 1 ? 1.25 : 1)) + setupFee;
  
  // Freight
  const zone = getZone(zip);
  const weight = estimateWeight(productType, quantity);
  const freightCost = freightSheet.getFreight(zone, weight);
  
  // Total
  const subtotal = blankCost + decoCost + freightCost;
  const margin = subtotal * 0.35;
  const total = subtotal + margin;
  
  return { blankCost, decoCost, freightCost, total };
}
```

I'm not a developer. I built this with ChatGPT helping me debug over two weekends. It's not elegant, but it works.

## Step 4: Auto-Generate the Quote Document

When the script finishes, it triggers a second Zapier action: create a PandaDoc document from a template. The template has merge fields for:

- Client company name
- Quote number
- Line items (blank, decoration, freight as separate rows)
- Total
- Terms (net 30, FOB origin, etc.)
- Expiration date (14 days from generation)

PandaDoc sends it to the client's email automatically. I get a notification. If they don't open it within 48 hours, PandaDoc sends a reminder.

## Step 5: Handle the Edge Cases

Not everything automates cleanly. About 30% of quotes need manual intervention. Here's what breaks:

- **Unusual products** (custom shaped items, specialty fabrics) aren't in the database
- **International shipping** requires manual freight quotes
- **Rush orders** need expedite fees I haven't standardized
- **Pricing disputes** where a client wants a discount beyond their tier

For these, the script flags the quote row with "MANUAL REVIEW" and emails me. I handle it by hand and enter the final numbers into PandaDoc manually.

## The Results After Four Months

- Average quote turnaround: from 8 hours to 4 minutes
- Win rate on quotes: went from ~25% to ~40% (I attribute this to speed and consistency)
- Time spent quoting per week: from ~6 hours to ~45 minutes
- Errors in quotes: dropped from roughly 1 in 5 to nearly zero

The biggest unexpected benefit: I can now quote while traveling. A client emails, I forward to my intake form link, and the system handles it. I review on my phone.

## The Honest Trade-Off

The system is rigid. When a supplier changes their pricing structure (like switching from per-unit to tiered), I have to rewrite the lookup logic. I've done this twice and it took about 3 hours each time. The automation also feels
