# Automation merch quote

# How I Automate Merchandise Quotes to Save Time and Grow My Business  

Creating accurate, on‑brand quotes for custom merchandise can feel like a never‑ending loop of spreadsheets, emails, and back‑and‑forth revisions. I solved that bottleneck by building a fully automated quoting system that pulls product data, calculates costs, generates a polished PDF, and sends it straight to the client—no manual copy‑pasting required. Below is the exact workflow I use, the tools that make it possible, and a candid look at the one trade‑off you’ll need to manage.

---

## Why Automation Matters  

| Pain Point | How Automation Helps |
|------------|----------------------|
| **Time spent gathering SKU data** | Pull live pricing from a Google Sheet or API. |
| **Human error in calculations** | Fixed formulas prevent mis‑typed numbers. |
| **Inconsistent branding** | Pre‑designed PDF templates keep every quote uniform. |
| **Delayed response to prospects** | Instant email delivery shortens the sales cycle. |

Even a modest increase in quote speed can lift conversion rates by double‑digit percentages, especially when prospects receive professional documentation within minutes of their request.

---

## The Tool Stack I Trust  

| Tool | Role | Pricing (USD) | Why I Chose It |
|------|------|----------------|----------------|
| **Google Sheets** | Central product & pricing database | Free | Cloud‑based, easy collaboration, native formulas. |
| **Typeform** | Front‑end questionnaire for prospect details | $35/mo (basic) | Conversational UI, Zapier integration, custom branding. |
| **Zapier** | Automation hub linking apps | $20/mo (starter) | No‑code, supports multi‑step Zaps, reliable error handling. |
| **PDFMonkey** | Dynamic PDF generation from templates | $15/mo (starter) | Simple JSON data mapping, high‑resolution output. |
| **Gmail** | Email delivery of quotes | Free (personal) | Direct integration with Zapier, can use custom domains. |

*All tools offer free tiers; you can start the system with no upfront cost and upgrade as volume grows.*

---

## Step‑by‑Step Blueprint  

Below is the exact sequence I built in Zapier. Each step includes the precise settings I use, so you can duplicate the flow without guesswork.

### 1. Capture the Quote Request  

1. **Create a Typeform** named *“Merch Quote Request”* with the following fields:  
   - **Company Name** (short text)  
   - **Contact Email** (email)  
   - **Product SKU** (dropdown populated manually with top‑selling items)  
   - **Quantity** (number)  
   - **Additional Notes** (long text, optional)  

2. **Enable “Allow multiple submissions”** so repeat customers can request new quotes without creating a new form.

### 2. Store the Data in Google Sheets  

1. In Zapier, set the trigger **Typeform → New Entry**.  
2. Add an **Action → Google Sheets → Create Spreadsheet Row**.  
   - **Spreadsheet**: *“Merch Quote DB”*  
   - **Worksheet**: *“Requests”*  
   - Map each Typeform field to a column (e.g., `A = Timestamp`, `B = Company Name`, `C = SKU`, `D = Quantity`).  

*Tip:* Include a hidden column **“Status”** with default value **“Pending”** for later tracking.

### 3. Pull Current Pricing  

1. In the same Google Sheet, maintain a **“Pricing”** tab with columns: `SKU`, `Unit Cost`, `Profit Margin %`.  
2. Use a **VLOOKUP** in the “Requests” tab to auto‑populate **Unit Cost** and **Margin** based on the selected SKU:  

   ```excel
   =VLOOKUP(C2, Pricing!A:C, 2, FALSE)   // Unit Cost
   =VLOOKUP(C2, Pricing!A:C, 3, FALSE)   // Margin %
   ```

3. Add a **Calculated Column** for **Total Price**:  

   ```excel
   =D2 * (E2 * (1 + F2/100))
   ```

   *Explanation:* Quantity × (Unit Cost × (1 + Margin%)).  

### 4. Generate a PDF Quote  

1. In Zapier, add **Action → PDFMonkey → Create Document**.  
2. Use a pre‑designed template (see *Appendix A* for the .docx file). The template contains placeholders like `{{company_name}}`, `{{sku}}`, `{{quantity}}`, `{{unit_cost}}`, `{{total_price}}`.  
3. Map the fields from the Google Sheet row to the JSON payload required by PDFMonkey.  

   Example JSON:

   ```json
   {
     "company_name": "{{Company Name}}",
     "sku": "{{SKU}}",
     "quantity": "{{Quantity}}",
     "unit_cost": "{{Unit Cost}}",
     "total_price": "{{Total Price}}",
     "notes": "{{Additional Notes}}"
   }
   ```

4. Set **Output Format** to **PDF** and enable **High‑Resolution** for crisp branding.

### 5. Email the Quote  

1. Add **Action → Gmail → Send Email**.  
2. Populate the fields:  
   - **To:** `{{Contact Email}}`  
   - **Subject:** `Your Merchandise Quote – {{Company Name}}`  
   - **Body:** A short thank‑you note and a reminder of next steps.  
   - **Attachment:** Use the PDF file URL returned by PDFMonkey.  

3. Turn on **“Reply‑To”** with your sales address so prospects can respond directly.

### 6. Update the Request Status  

1. Final Zapier step: **Action → Google Sheets → Update Spreadsheet Row**.  
2. Set **Status** to **“Sent”** and log the **Quote PDF URL** for future reference.

---

## The Numbers: What I Gained  

| Metric | Before Automation | After Automation |
|
