# Automation merch quote

# Automating Your Merch Quote Process: A Practical Guide

When I first started selling custom apparel, the quoting stage was a nightmare. I spent hours drafting PDFs, emailing clients back and forth, and manually calculating shipping and production costs. After a few trial runs, I realized that a small amount of automation could cut that time in half and reduce errors. Below is the exact workflow I use now—complete with tools, step‑by‑step instructions, and one honest limitation that keeps me honest.

---

## 1. Capture the Order Details

| Tool | Why It Works | Quick Setup |
|------|--------------|-------------|
| **Google Forms** | Free, auto‑exports to Sheets, easy to embed on a website | Create a new form → Add fields: Product type, size, color, quantity, custom text, shipping address. |
| **Typeform** | More visual, conditional logic (e.g., show shipping options only if shipping is chosen) | Use the “If this, then that” rule to streamline the form. |
| **Zapier** | Connects any form to a spreadsheet or database | Set up a Zap: Form → Google Sheet (or Airtable). |

> **Tip:** Keep the form short—no more than 10 questions—to avoid drop‑offs.

---

## 2. Calculate Production Costs

| Step | Tool | What to Do |
|------|------|------------|
| 1 | **Google Sheets** | Create a cost table: <br>• Base cost per product (e.g., t‑shirt $6.50) <br>• Print cost per unit ($1.20) <br>• Shipping rates (flat $4.99 or tiered) |
| 2 | **VLOOKUP or INDEX/MATCH** | Pull the correct cost based on product type & quantity. |
| 3 | **IF/ELSE logic** | Add a surcharge for rush orders: `=IF(Quantity>50, ProductionCost*1.10, ProductionCost)` |

> **Formula Example:**  
> ```excel
> =VLOOKUP(ProductType, CostTable, 2, FALSE) * Quantity + IF(Quantity>50, 0.10*VLOOKUP(ProductType, CostTable, 2, FALSE), 0)
> ```

---

## 3. Add Shipping & Taxes

1. **Shipping Calculator API** – e.g., Shippo or EasyPost.  
   *Integrate via Zapier:*  
   ```json
   {
     "service_level": "Ground",
     "origin_zip": "10001",
     "destination_zip": "90210",
     "weight": 0.5
   }
   ```
2. **Tax API** – Avalara or TaxJar.  
   *Add a tax line based on the destination state.*  

> **Remember:** Some states have no sales tax on apparel. Store the tax rate in a separate sheet for quick reference.

---

## 4. Generate the Quote PDF

| Tool | How It Helps |
|------|--------------|
| **DocuSign** | Auto‑populate a PDF template with client data. |
| **PDFShift** | Convert a Google Doc or HTML page to PDF via API. |
| **Zapier** | Trigger PDF creation once the form is submitted. |

**Template Fields (example):**
- Client Name
- Order Summary (item, quantity, unit price, subtotal)
- Shipping Cost
- Tax
- Total

> **Automation Flow:**  
> 1. Form → Google Sheet → Zapier → PDF API → Email to client.

---

## 5. Send the Quote & Collect Payment

1. **Sendinblue** or **Mailchimp** – send the PDF as an attachment.  
2. **Stripe Checkout** – embed a “Pay Now” button in the email.  
3. **Zapier** – once payment is confirmed, update the status in the Google Sheet (e.g., “Paid”).  

---

## 6. Keep the System Updated

| What to Monitor | Frequency | Tool |
|-----------------|-----------|------|
| Production cost changes | Monthly | Update the cost table in Google Sheets |
| Shipping rate fluctuations | Weekly | Pull new rates via API |
| Tax law changes | Quarterly | Subscribe to tax alerts from the API provider |

---

## One Honest Limitation

While this system cuts quoting time from about **30 minutes** to **under 5 minutes**, it **requires manual data entry for the initial cost tables** (product base costs, print rates, etc.). If your supplier changes prices unexpectedly, you’ll need to update the spreadsheet manually, which can introduce a lag of up to a day. Keep a quick reference log and set a reminder to review costs at least once per month.

---

### Bottom Line

Automating your merch quote process doesn’t mean you can’t keep a human touch. Use these tools to handle the repetitive calculations and communications, then step in for the creative and quality‑control decisions that only a human can make. The result? Faster quotes, fewer errors, and happier customers—all while freeing you to focus on growing your brand.
