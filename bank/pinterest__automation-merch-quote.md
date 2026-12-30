# Automation merch quote

# Automating Your Merch Quote Process: A Step‑by‑Step Guide

When I first started selling custom apparel, I was overwhelmed by the endless back‑and‑forth emails, spreadsheet tweaks, and manual price calculations. The result? Late responses, inconsistent quotes, and a growing frustration that I could have avoided. After testing dozens of tools and building a few custom scripts, I finally nailed a repeatable, error‑free workflow that lets me deliver accurate quotes in minutes—no matter how many products a customer requests.

Below is the exact process I use today, with every tool, setting, and calculation spelled out. Feel free to copy, tweak, or extend it to fit your own shop.

---

## 1. Gather the Core Data

| Item | Why It Matters | Typical Source |
|------|----------------|----------------|
| Product SKU | Identifies the base cost and design file | Inventory system or CSV |
| Quantity | Bulk‑discount thresholds | Customer request |
| Print Area | Determines ink usage | Design file metadata |
| Shipping Method | Affects final price | Shipping calculator |

*Tip:* Keep a master spreadsheet that links each SKU to its base cost, recommended retail price, and any volume discounts.

---

## 2. Set Up a Quote Template in Google Sheets

1. **Create a new Google Sheet** and name it `Quote Generator`.
2. **Columns**:  
   - `SKU`  
   - `Base Cost` (auto‑filled)  
   - `Quantity`  
   - `Print Area (in²)`  
   - `Ink Cost (per in²)`  
   - `Bulk Discount (%)`  
   - `Shipping Cost`  
   - `Total Cost`  
   - `Suggested Retail`  
3. **Formulas**:  
   ```excel
   =BASE_COST + (PRINT_AREA * INK_COST * QUANTITY) - (BASE_COST * BULK_DISCOUNT/100) + SHIPPING_COST
   ```
   *This formula automatically calculates the final cost for any line item.*

4. **Data Validation**:  
   - Use drop‑down lists for SKU and shipping method to prevent typos.
   - Conditional formatting: highlight totals that exceed a predefined threshold (e.g., $250) in red.

---

## 3. Automate Data Import with Zapier

1. **Trigger**: New order form submission (e.g., Typeform, Google Forms).
2. **Action**:  
   - **Lookup** SKU in the inventory table to pull `Base Cost` and `Ink Cost`.
   - **Create Row** in the `Quote Generator` sheet with all fields.
3. **Schedule**: Set to run every 5 minutes so you always have the latest data.

*Why Zapier?* It handles the data transfer without any coding, and the free tier is enough for a small shop.

---

## 4. Calculate Bulk Discounts

Create a simple script in Google Apps Script to apply discount tiers:

```javascript
function applyBulkDiscount() {
  var sheet = SpreadsheetApp.getActiveSheet();
  var range = sheet.getDataRange();
  var values = range.getValues();

  values.forEach(function(row, i){
    if(i === 0) return; // skip header
    var qty = row[2];
    var discount = 0;
    if (qty >= 100) discount = 15;
    else if (qty >= 50) discount = 10;
    else if (qty >= 20) discount = 5;
    sheet.getRange(i+1, 6).setValue(discount); // Bulk Discount column
  });
}
```

Run this script manually or set a trigger to execute every hour.

---

## 5. Generate a PDF Quote

1. **Google Docs**: Create a template with placeholders (`{{SKU}}`, `{{Total Cost}}`, etc.).
2. **Zapier Action**: `Create Document from Template` using the data from the sheet.
3. **PDF Export**: Save the filled document as a PDF and email it to the customer.

*Result:* A professional, branded PDF that you can send instantly.

---

## 6. Limitations & Trade‑Offs

> **Honest Limitation**: The system assumes that every SKU has a single, fixed ink cost per square inch. If you offer multiple print colors or special finishes, you’ll need a more complex pricing model. In that case, consider adding an extra column for “Finish Type” and a lookup table that multiplies the base ink cost by a finish multiplier.

---

## 7. Quick Checklist

- [ ] Inventory sheet updated weekly
- [ ] Zapier workflow active and tested
- [ ] Bulk discount script running hourly
- [ ] PDF template refreshed with latest branding
- [ ] Customer email template includes a clear CTA

---

By following these steps, I’ve slashed the time it takes to produce a quote from several hours to under five minutes, while keeping pricing accurate and consistent. Feel free to adapt the workflow to your own tools—what matters most is that the process is repeatable and auditable. Happy quoting!
