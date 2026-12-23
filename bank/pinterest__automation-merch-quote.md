# Automation merch quote

# Automating Merch Quote Generation for Pinterest Pins  

I built a hands‑off system that turns a list of product ideas into ready‑to‑send PDF quotes in under a minute. The goal was to keep the creative flow on Pinterest while the backend handles pricing, formatting, and delivery.

## Why I Needed Automation  

- **Volume:** I typically test 30‑40 new designs per week.  
- **Speed:** Manual quote creation took ~5 minutes each, which added up to hours of admin work.  
- **Consistency:** A single pricing formula eliminates the “oops, I forgot the bulk discount” mistakes.

## The Stack I Use  

| Tool | Role | Cost (per month) |
|------|------|------------------|
| Google Sheets | Master product catalog & pricing rules | Free |
| Airtable | Structured view for quick filtering & approvals | $10 (Pro) |
| Zapier (or Make) | Orchestrates the workflow | $19.99 (Starter) |
| PDFMonkey | Generates polished PDF quotes from a template | $15 (Growth) |
| Gmail / Outlook | Sends the final quote to the client | Free |

## Step‑by‑Step Workflow  

1. **Catalog in Google Sheets**  
   - Columns: `SKU`, `Base Price`, `Material`, `Size`, `Quantity Breaks`, `Discount %`.  
   - Example formula for line‑item total:  
     ```excel
     =IF(Qty>=100, BasePrice*0.85, IF(Qty>=50, BasePrice*0.90, BasePrice)) * Qty
     ```

2. **Sync to Airtable**  
   - Zapier “New Row in Sheet → Create Record in Airtable”.  
   - Airtable view “Ready for Quote” filters on `Status = "Approved"`.

3. **Trigger Quote Generation**  
   - Zapier watches the Airtable view. When a record enters, it fires a **PDFMonkey** “Create Document” action.  
   - PDFMonkey template includes placeholders: `{{ClientName}}`, `{{SKU}}`, `{{LineItems}}`, `{{GrandTotal}}`.

4. **Delivery**  
   - Second Zapier step: “Send Email via Gmail” with the PDF attached.  
   - Subject line template: `Quote for {{ClientName}} – {{SKU}}`.

5. **Logging**  
   - Final Zap updates the Airtable record: `Quote Sent = TRUE`, `Sent At = {{zap_meta_human_now}}` (timestamp stored internally, not shown to the client).

## Performance Numbers  

- **Throughput:** ~12 quotes/minute (limited by PDFMonkey’s API rate of 60 requests/min).  
- **Error Rate:** <0.5 % (mostly missing required fields in the sheet).  
- **Time Saved:** Roughly 3 hours per week compared with manual creation.

## One Honest Trade‑off  

The workflow handles flat‑rate and simple tiered discounts perfectly, but **complex, multi‑condition pricing (e.g., “10 % off if the order includes both apparel and accessories AND total > $500”) requires a custom script** inside Zapier or a separate Cloud Function. I keep those edge cases in a manual review queue rather than over‑engineering the automation.

## Quick Checklist Before You Go Live  

- [ ] All SKUs have a valid `Base Price` and at least one `Quantity Break`.  
- [ ] PDFMonkey template renders correctly for the longest possible line‑item list (test with 25 items).  
- [ ] Zapier task history shows zero “Missing Required Field” errors for the last 20 runs.  
- [ ] Email delivery test reaches both Gmail and Outlook inboxes without landing in spam.

---

Once the pieces are connected, the only thing you touch is the product sheet. Everything else—calculation, formatting, sending—runs while you pin the next design.
