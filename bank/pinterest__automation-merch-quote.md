# Automation merch quote

# How I Automated My Merchandise Quote System – A Step‑by‑Step Blueprint

When I first started selling custom tees, I spent hours each day manually calculating costs, adding my markup, and typing out quotes for potential buyers. The process was error‑prone and stole precious time I could have spent designing new products. After a few frustrating weeks, I built an automated workflow that now generates accurate quotes instantly, every time a customer shows interest. Below is the exact setup I use, the tools involved, and the single trade‑off you should be aware of.

---

## Why Automation Matters

- **Speed** – A quote is delivered in seconds, keeping the buyer’s excitement alive.  
- **Accuracy** – No more mis‑typed numbers or missed shipping fees.  
- **Scalability** – Whether you have 10 or 10,000 inquiries, the system handles them all.

---

## Core Tools I Use

| Tool | Role | Cost (USD) |
|------|------|------------|
| **Google Sheets** | Central data hub (product catalog, base costs, profit margins) | Free |
| **Printful API** | Real‑time product cost retrieval (base garment, printing, packaging) | Free tier available; pay per order |
| **Zapier** | Connects the form, Sheets, and email; runs the automation | Free plan up to 100 tasks/month, paid plans for higher volume |
| **Typeform** (or any form builder) | Captures customer request details (product, quantity, shipping destination) | Free tier; paid plans for advanced logic |
| **Gmail** (or any SMTP) | Sends the final quote to the prospect | Free |

*You can substitute any of these with equivalents (e.g., Integromat instead of Zapier, Airtable instead of Google Sheets) – the logic stays the same.*

---

## Step‑by‑Step Setup

### 1. Build the Product Catalog in Google Sheets
Create a sheet named **“Catalog”** with these columns:

| A | B | C | D | E |
|---|---|---|---|---|
| **SKU** | **Product Name** | **Base Cost** | **Desired Margin %** | **Shipping Cost (US)** |

- **Base Cost** is fetched from Printful (see step 2).  
- **Desired Margin %** is the profit you want on each unit (e.g., 30%).  
- **Shipping Cost** can be a flat rate or a lookup table for zones.

Add a formula in column **F** (**Final Unit Price**) to calculate the selling price:

```excel
=ROUND(C2 * (1 + D2/100) + E2, 2)
```

This rounds the price to two decimal places.

### 2. Pull Live Product Costs from Printful
1. Sign up for a Printful account and generate an **API key**.  
2. In Zapier, create a **“Webhooks by Zapier – GET”** step.  
3. Use the endpoint:  

```
https://api.printful.com/products/{SKU}
```

4. Map the `retail_price` field (or `variant_price`) back into the **Base Cost** column of the “Catalog” sheet using a **“Update Spreadsheet Row”** action.  
5. Schedule this Zap to run **daily** so your cost data stays current.

### 3. Capture Quote Requests with Typeform
Design a short form:

1. **Product SKU** – dropdown linked to your catalog.  
2. **Quantity** – numeric field.  
3. **Shipping Destination** – country selector.  

Enable **“Redirect on Completion”** to a thank‑you page that confirms receipt.

### 4. Compute the Quote in Zapier
Create a new Zap triggered by **“New Entry”** in Typeform.

1. **Lookup Row** – Find the matching SKU in the “Catalog” sheet.  
2. **Calculate Total** – Add a **“Formatter – Numbers”** step:  

   ```
   Total = Final Unit Price * Quantity
   ```

3. **Add Shipping** – Use a **“Lookup Spreadsheet”** step to pull the correct shipping cost for the selected country and add it to the total.

4. **Generate Email** – In the final action, use **Gmail** to send an email:

   ```
   Subject: Your Custom Merchandise Quote
   Body:
   Hi {{first_name}},

   Thank you for your interest in our {{product_name}}. Here’s a quick breakdown:

   • Unit price (incl. profit & domestic shipping): ${{final_unit_price}}
   • Quantity: {{quantity}}
   • Shipping to {{country}}: ${{shipping_cost}}
   • **Total Quote:** ${{total_price}}

   Let me know if you’d like to proceed or need any adjustments.

   Best,
   [Your Name]
   ```

### 5. Test the End‑to‑End Flow
- Submit a test entry in Typeform.  
- Verify that the Zap fetches the correct base cost, applies the margin, adds shipping, and fires the email.  
- Double‑check the numbers against a manual calculation to confirm accuracy.

---

## Sample Quote Template (Copy‑Paste)

```
Hi {{first_name}},

Here’s the quote for your custom {{product_name}}:

- Unit price (incl. profit & domestic shipping): ${{final_unit_price}}
- Quantity: {{quantity}}
- Shipping to {{country}}: ${{shipping_cost}}
- **Total:** ${{total_price}}

Feel free to reply if you’d like any changes or to place the order.

Thanks,
[Your Name]
```

You can store this template in a separate Google Docs file and reference it in Zapier, making future edits painless.

---

## One Honest Limitation

The workflow relies on **Printful’s API uptime**. If the API experiences downtime, the “Base Cost” column won’t refresh, and you could end up quoting outdated prices. To mitigate this, set up a **Zapier error notification** (e.g., Slack alert) that triggers whenever a GET request fails, so you can manually verify costs before responding.

---

## TL;
