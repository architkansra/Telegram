# Automation merch quote

# Automating Your Merchandise Quote Process: A Step‑by‑Step Guide  

*By a designer who turned a chaotic quoting routine into a smooth, repeatable system.*

---

## Why I Decided to Automate

When I first started selling custom tees, hoodies, and stickers, every quote was a manual spreadsheet entry. A single request could involve:

- 3 product types  
- 2‑5 size options per product  
- Variable artwork fees  
- Shipping cost calculations for at least three regions  

I found myself spending **30‑45 minutes** per inquiry, and errors slipped in as the volume grew. The turning point was when I realized that the same calculations repeated for every client. If a computer can add numbers, why not let it generate a professional quote for me?

---

## 1. Map the Quote Workflow

Before touching any tool, I wrote down every step the quote had to pass through:

| Step | Description | Input | Output |
|------|-------------|-------|--------|
| 1 | Capture client request | Google Form submission | JSON payload |
| 2 | Look up product base costs | SKU list (Airtable) | Base price |
| 3 | Apply mark‑up & discounts | Percentage rules | Adjusted price |
| 4 | Calculate quantity totals | Quantity field | Line total |
| 5 | Add shipping estimate | Weight & destination | Shipping cost |
| 6 | Assemble PDF quote | All values | PDF file |
| 7 | Email quote to client | PDF + client email | Sent email |

Having a visual map helped me spot unnecessary loops and decide which parts could be fully automated.

---

## 2. Choose the Right Tools (All Still Available)

| Task | Tool I Use | Reason |
|------|------------|--------|
| Data store | **Airtable** (base with tables for Products, Mark‑ups, Shipping Zones) | Spreadsheet familiarity + relational links |
| Form capture | **Google Forms** (connected to a Google Sheet) | Free, easy to embed on a website |
| Automation engine | **Zapier** (free tier + paid plan for higher volume) | No‑code triggers and actions |
| PDF generation | **PDFMonkey** (template‑driven API) | Turns a JSON payload into a branded PDF in seconds |
| Email dispatch | **Gmail** (via Zapier) | Reliable delivery, customizable body |

If you prefer an all‑in‑one platform, **Make (formerly Integromat)** can replace Zapier and PDFMonkey with built‑in HTTP modules and PDF creation blocks. The choice depends on where you feel most comfortable working.

---

## 3. Build a Robust Quote Template

I created a single **Google Sheet** that acts as the master reference for pricing. The sheet contains:

- **Column A:** SKU  
- **Column B:** Base Cost (USD)  
- **Column C:** Mark‑up % (default 30)  
- **Column D:** Weight (lb)  
- **Column E:** Size multiplier (e.g., 1 for S, 1.2 for M, 1.5 for L)  

The **Total Price** formula in column F looks like this:

```
=ROUND( (B2 * (1 + C2/100)) * D2 * E2 , 2 )
```

A second sheet, **“ShippingRates”**, lists zones (US‑Continental, EU, International) with per‑pound rates. I later reference this sheet from Zapier using the “Find Record” action.

---

## 4. Set Up the Automation (Zapier Example)

Below is the exact flow I built in Zapier. Each step includes the key settings I used.

1. **Trigger – New Google Form Response**  
   - App: Google Forms  
   - Event: *New Form Response*  
   - Connect the form that collects: client name, email, product SKUs, quantities, destination country.

2. **Action – Find Product Record in Airtable**  
   - App: Airtable  
   - Event: *Find Record*  
   - Search Formula: `SKU = "{{zap_meta__input_data__sku}}"`  
   - Returns: Base Cost, Mark‑up %, Weight, Size multiplier.

3. **Action – Compute Line Total (Code by Zapier)**  
   - Language: JavaScript  
   - Input: `baseCost`, `markup`, `quantity`, `sizeMultiplier`  
   - Code:  

   ```javascript
   const total = (baseCost * (1 + markup/100)) * quantity * sizeMultiplier;
   return { lineTotal: total.toFixed(2) };
   ```

4. **Action – Find Shipping Rate**  
   - App: Airtable (ShippingRates table)  
   - Search Formula: `Zone = "{{zap_meta__input_data__destination}}"`  
   - Returns: `ratePerLb`.

5. **Action – Compute Shipping Cost (Code by Zapier)**  
   - Input: `weight`, `quantity`, `ratePerLb`  
   - Code:  

   ```javascript
   const shipCost = weight * quantity * ratePerLb;
   return { shippingCost: shipCost.toFixed(2) };
   ```

6. **Action – Create PDF Quote (PDFMonkey)**  
   - Template: Upload a PDF with placeholders `{{client_name}}`, `{{line_total}}`, `{{shipping_cost}}`, `{{grand_total}}`.  
   - Data: Populate placeholders with values from previous steps and calculate `grand_total = lineTotal + shippingCost`.

7. **Action – Send Email (Gmail)**  
   - To: `{{zap_meta__input_data__email}}`  
   - Subject: “Your
