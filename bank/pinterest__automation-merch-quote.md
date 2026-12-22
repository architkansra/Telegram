# Automation merch quote

# Automating Merch Quote Generation for Print‑On‑Demand Stores  

I run a small print‑on‑demand shop that sells custom tees, mugs, and posters. Early on I spent hours copying product prices, shipping tiers, and discount rules into a spreadsheet every time a customer asked for a bulk quote. After a few months I built a fully automated quote engine that now spits out a polished PDF in under 30 seconds. Below is the exact stack, the step‑by‑step flow, and the numbers that keep it running smoothly.

## Tools I Use  

| Component | Why I Chose It | Cost (per month) |
|-----------|----------------|------------------|
| **Google Sheets** | Central price matrix, easy to share with the design team | Free (within Workspace) |
| **Apps Script** | Native scripting inside Sheets, no external server needed | Free |
| **Printful API** | Real‑time product catalog, variant pricing, shipping rates | $0 (API access included with account) |
| **PDFMonkey** | Template‑based PDF generation via simple REST call | $19 for 1 000 renders |
| **Zapier (optional)** | Connects incoming quote requests from a Typeform to the sheet | $29 for 750 tasks |

All of these services have stable, versioned APIs, so the workflow has not broken in over two years.

## Step‑by‑Step Workflow  

1. **Collect the request** – A customer fills a short Typeform (product SKU, quantity, shipping country, any discount code). Zapier pushes the row into a “Quotes” sheet.  
2. **Lookup base pricing** – Apps Script reads the SKU, pulls the current base price and variant options from the Printful `catalog/variant` endpoint, and writes them into the same row.  
3. **Apply volume discounts** – A small lookup table in the sheet (e.g., 1‑24 units = 0 %, 25‑49 = 5 %, 50‑99 = 10 %, 100+ = 15 %) is applied automatically.  
4. **Calculate shipping** – The script calls Printful’s `shipping/rates` endpoint with the destination country and total weight (derived from variant data). The cheapest rate is stored.  
5. **Build the quote object** – All line items, subtotals, discount, shipping, and grand total are assembled into a JSON payload.  
6. **Render PDF** – The payload is POSTed to PDFMonkey using a pre‑designed template (logo, terms, QR code for payment). PDFMonkey returns a signed URL.  
7. **Deliver** – Zapier emails the URL to the customer and logs the quote ID back in the sheet for reference.  

The whole chain runs in ~22 seconds from form submit to email delivery.

## Numbers That Matter  

- **Setup time:** ~4 hours (sheet design, script writing, template creation).  
- **Throughput:** 200 quotes/hour on the free Apps Script quota (30 min / day execution limit).  
- **Cost per quote:** $0.019 (PDFMonkey) + $0.001 (Zapier task) ≈ **$0.02**.  
- **Error rate:** <0.3 % (mostly due to temporary Printful API latency).  
- **Maintenance:** One script edit per quarter when Printful adds a new product line.

## The Trade‑Off  

The biggest limitation is the **Apps Script execution quota**. If a flash sale drives >200 quotes in a single hour, the script hits the 30‑minute daily runtime ceiling and the queue stalls. I mitigate this by batching requests into a “pending” tab and running a nightly catch‑up script, but a high‑volume store would eventually need a dedicated Cloud Function or a small Node.js worker to remove the quota ceiling.

## Final Thoughts  

Automating merch quotes turned a manual, error‑prone chore into a reliable, sub‑minute service that costs pennies per request. The stack stays completely serverless, keeps data in a familiar spreadsheet, and scales enough for most mid‑size shops. If you hit the quota wall, the migration path to a lightweight cloud function is straightforward—just move the same Apps Script logic into a Node runtime and point the same APIs at it.
