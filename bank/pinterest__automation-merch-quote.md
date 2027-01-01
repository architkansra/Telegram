# Automation merch quote

# Automating Merch Quote Generation for Print‑on‑Demand Stores  

I run a small print‑on‑demand shop and used to spend hours manually copying product specs into a spreadsheet, then emailing the customer a price. After a few weeks of trial and error I built a fully automated quote pipeline that now spits out a complete, branded quote in under five seconds per request. Below is the exact stack, the step‑by‑step flow, the numbers I see in production, and the one trade‑off I still live with.

---

## Tools I Use  

| Component | Why I Chose It | Key Settings |
|-----------|----------------|--------------|
| **Google Forms** | Free, no‑code front end for customers to submit design ideas, quantities, and shipping zip. | Required fields: product type, size, color, quantity, zip code. |
| **Google Sheets** | Acts as the central log and staging table. | One sheet “Raw Requests”, one sheet “Quotes Ready”. |
| **Zapier (or Make)** | Connects Forms → Sheets → API without writing server code. | Two Zaps: *Form → Sheet* (instant), *Sheet → Printful API* (trigger on new row). |
| **Printful API (v2)** | Returns real‑time base price, variant SKU, and mockup URL. | API key stored in Zapier’s “Secret” store; rate limit 60 calls/minute. |
| **Google Docs + Apps Script** | Generates a polished PDF quote with logo, line items, and terms. | Template uses `{{placeholders}}` replaced by script. |
| **Gmail API (via Zapier)** | Sends the PDF to the customer automatically. | Uses a dedicated “quotes@” address for reply tracking. |

---

## Step‑by‑Step Workflow  

1. **Customer submits a request** – The Google Form validates required fields and writes a row to *Raw Requests* (timestamp, form ID, all answers).  
2. **Zapier picks up the new row** – A “New Spreadsheet Row” trigger fires instantly.  
3. **Build the Printful payload** – A **Code by Zapier** step (JavaScript) maps form fields to the Printful `POST /quotes` endpoint:  
   ```js
   return {
     external_id: `quote-${$inputData.rowId}`,
     items: [{
       variant_id: $inputData.variantId,   // looked up from a static variant‑map sheet
       quantity: parseInt($inputData.qty, 10),
       files: [{ url: $inputData.designUrl }]
     }],
     shipping: {
       address: { zip: $inputData.zip, country: "US" }
     }
   };
   ```  
4. **Call Printful** – Zapier’s **Webhooks** action sends the payload. The response includes `price`, `currency`, `shipping_rate`, and a `mockup_url`.  
5. **Write results back to Sheets** – A second **Google Sheets** action updates the *Quotes Ready* sheet with the returned numbers and the mockup link.  
6. **Generate PDF** – An **Apps Script** bound to the *Quotes Ready* sheet runs on edit: it copies a Google Docs template, replaces `{{customer_name}}`, `{{product}}`, `{{price}}`, `{{shipping}}`, `{{mockup}}`, then exports a PDF to Drive.  
7. **Email the quote** – Zapier’s **Gmail** action attaches the PDF and sends it from `quotes@myshop.com` with a short, branded message.  
8. **Log & follow‑up** – The same row gets a “sent” timestamp; a daily filter in Sheets shows any quotes older than 48 h without a reply, so I can nudge manually.

---

## Numbers That Matter  

| Metric | Current Value | How I Measured It |
|--------|---------------|-------------------|
| **Average end‑to‑end latency** | 4.2 seconds (Form → PDF in inbox) | Zapier task history timestamps |
| **Quotes processed per hour** | ~150 (peak) | Sheets row count / hour during a promo |
| **Printful API success rate** | 99.3 % | Zapier “Errored” vs “Success” counts |
| **PDF generation time** | 0.7 seconds per quote | Apps Script execution logs |
| **Monthly API cost** | $0 (Printful free tier) + $19.99 Zapier Starter | Billing dashboards |
| **Manual intervention needed** | 1–2 % (edge‑case variants, international shipping) | Manual review queue in Sheets |

---

## The Trade‑off  

**Rate‑limit ceiling** – Printful caps the quote endpoint at 60 requests per minute. During a flash sale I hit that ceiling and Zapier started queuing tasks, adding up to 30 seconds of extra latency per quote. The workaround is a simple **throttle step** (Zapier’s “Delay” action set to 1 second) which smooths the flow but adds a tiny constant overhead. If you expect >3,60
