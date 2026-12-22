# Automation merch quote

# How I Automate Merch Quote Creation for Faster Turnaround

I run a small print‑on‑demand shop that ships custom apparel, mugs, and tote bags. For a long time every quote meant opening a spreadsheet, copying pricing tables from Printful, calculating taxes, and then typing a PDF by hand. The process ate 30 minutes per request and capped me at roughly 40 quotes a week.

Below is the exact workflow I built to cut that time down to under five minutes while still keeping the numbers accurate.

## 1. Capture the request with a single form  
**Tool:** Google Forms (free)  
**Fields:**  
- Customer name & email  
- Product type (dropdown: tee, hoodie, mug, tote)  
- Variant (size, color)  
- Quantity  
- Print method (DTG, sublimation, embroidery)  
- Artwork file upload (max 25 MB)  
- Special notes (placement, rush, etc.)

The form writes each submission to a Google Sheet automatically.

## 2. Push the row into a structured database  
**Tool:** Zapier (free tier, 100 tasks/month) → Airtable base  
**Zap steps:**  
1. Trigger: New row in Google Sheets  
2. Action: Create record in Airtable “Quotes” table, mapping every form field to a column.  
3. Action: Tag the record with “Pending” status.

Airtable gives me a clean UI to review, filter, and add manual notes before the calculation runs.

## 3. Pull real‑time product pricing from Printful  
**Tool:** Make (formerly Integromat) – HTTP module + Printful API  
**Scenario:**  
- Watch Airtable for records with status “Pending”.  
- For each record, call `GET /catalog/variant/{variant_id}` to fetch base price, print‑area surcharge, and shipping estimate for the destination ZIP.  
- Multiply by quantity, add a 12 % markup (my standard margin), and calculate sales tax based on the customer’s state (using a static tax‑rate table stored in Airtable).  
- Write the final line‑item total back to the Airtable record in a “Quote Total” field.  
- Update status to “Calculated”.

The whole loop processes a batch of 20 records in ~12 seconds.

## 4. Generate a polished PDF quote  
**Tool:** Google Docs template + Apps Script (bound to the Airtable base via a webhook)  
**Template placeholders:** `{{CustomerName}}`, `{{Product}}`, `{{Variant}}`, `{{Qty}}`, `{{UnitPrice}}`, `{{Subtotal}}`, `{{Tax}}`, `{{GrandTotal}}`, `{{ValidUntil}}` (set to 14 days from generation).  
**Script flow:**  
1. Webhook receives Airtable record ID when status becomes “Calculated”.  
2. Pulls the record, merges data into the Doc template, exports as PDF.  
3. Saves PDF to a dedicated Google Drive folder named “Quotes”.  
4. Returns the Drive file link to Airtable (field “Quote PDF”).

## 5. Deliver the quote automatically  
**Tool:** Zapier – Gmail action  
**Trigger:** Airtable record updated, field “Quote PDF” not empty.  
**Action:** Send email from my support address with the PDF attached, a short personal note, and a “Approve” button that links back to an Airtable form for the client to confirm.

## Results (numbers that have held steady for months)

| Metric | Before automation | After automation |
|--------|-------------------|------------------|
| Avg. time per quote | 30 min | 4 min |
| Quotes processed per week | 40 | 210 |
| Manual touch‑points per quote | 5 | 1 (review only) |
| Error rate (price mismatch) | 3 % | <0.2 % |

The system now handles the bulk of the work while I only intervene on edge cases.

## One honest limitation  

The automation assumes a **fixed markup and a static tax table**. When a customer asks for a non‑standard embroidery location, a specialty fabric, or a split‑shipment to multiple addresses, the Printful API doesn’t return a line‑item for those variables. In those cases I still have to open the quote, adjust the numbers manually, and re‑run the PDF generation. The trade‑off is a 95 % hands‑off flow versus a few minutes of manual correction on the remaining 5 % of orders.

---

If you’re building a similar pipeline, start with the form → sheet → Airtable link; it’s the cheapest way to get a searchable, filterable backlog before you add the API calls. The rest of the stack (Make, Apps Script, Zapier) scales without any code changes once the data model is stable.
