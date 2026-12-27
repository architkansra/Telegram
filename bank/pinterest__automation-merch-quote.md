# Automation merch quote

# How I Automated Merch Quotes With Zapier and Airtable

I run a small print-on-demand shop, and quoting used to eat my afternoons. A customer would ask for 50 hoodies, 100 mugs, and 30 tote bags, and I'd open five supplier tabs, type the same SKUs into three different calculators, and copy unit prices into a spreadsheet by hand. One quote took 18 minutes on a good day. Now the same quote takes 90 seconds, and I built the whole system in one Saturday.

The core idea is simple: one intake form feeds one database, and that database pushes a structured request to every supplier API I use. I no longer retype anything.

## The stack I actually use

- **Airtable** as the single source of truth for every product, variant, and supplier price tier
- **Zapier** to move data between Airtable, supplier portals, and my email
- **Google Sheets** as a human-readable backup of every quote generated
- **Printify and Printful** connected through their APIs for base cost lookups
- **Make.com** for one step where Zapier's free tier ran out of tasks

## The build, step by step

**1. Normalize the product catalog in Airtable.**  
I created one table called `Products` with these columns: `SKU`, `Supplier`, `Base Cost`, `MOQ`, `Lead Time Days`, `Shipping Zone`, `Last Verified`. Every SKU I sell has exactly one row per supplier. If a hoodie is available from two suppliers, it gets two rows. This took about two hours because I had 140 SKUs, but it eliminated every "which supplier was that?" question afterward.

**2. Build the intake form.**  
Airtable's native form posts directly into a `Quote Requests` table. Fields: `Customer Name`, `Email`, `Item SKU` (linked record to Products), `Quantity`, `Shipping ZIP`, `Deadline`. Linking SKU to the Products table means the form only accepts SKUs I actually stock. No more "do you have this in navy?" emails.

**3. Add a formula column for rough cost.**  
In `Quote Requests` I added a `Rough Unit Cost` field that looks up `Base Cost` from the linked Products record and multiplies by quantity. This gives me a sanity-check number before the real quote comes back. If a customer asks for 500 units and the rough cost looks wrong, I catch it immediately.

**4. Trigger supplier lookups with Zapier.**  
When a new `Quote Requests` record is created, Zapier fires a multi-step Zap. Step one queries the supplier API using the SKU and quantity. Step two writes the returned unit price, shipping estimate, and lead time into a `Supplier Quotes` table. Step three checks whether the returned price is more than 12% above the `Base Cost` in Airtable. If it is, Zapier sends me a Slack message saying "price drift on SKU-X." If it is within range, the Zap continues.

**5. Assemble the customer-facing quote.**  
A second Zap watches `Supplier Quotes` for a completed row, then creates a Google Sheets row with customer name, item, quantity, unit price, shipping, total, and lead time. I have a Sheets template with a `=SUM` total and a small margin calculator. I review it, tweak the margin if the order is large, and export to PDF.

**6. Send and log.**  
One final Zap emails the PDF to the customer and writes a `Sent` timestamp back to Airtable. I can filter my `Quote Requests` view by `Sent = blank` to see anything stuck in the pipeline.

## Numbers that matter

- Quote time: 18 minutes down to 90 seconds, roughly a 92% reduction
- Manual data entry: eliminated for SKUs, quantities, and supplier lookups
- Error rate: before, I misquoted about 1 in 8 orders because of a wrong price tier; after, zero misquotes in 40 quotes
- Cost: Airtable Pro at $20/month, Zapier Starter at $20/month, Make.com free tier, everything else free. Total $40/month against about 6 hours of saved labor per cycle

## One honest limitation

Supplier APIs are not always truthful about stock. Twice I have quoted a customer using a price that came back fine, only to learn at order time that the supplier was backordered by three weeks. The automation checks price, not inventory depth. For orders over 100 units I now add a manual step: I call or message the supplier to confirm stock before sending the final quote. That adds back about four minutes per large order, but it has saved me from two embarrassing backorder emails. If you build this, add an inventory-confirmation step or accept that risk.
