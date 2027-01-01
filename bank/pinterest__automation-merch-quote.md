# Automation merch quote

# Automating the Creation of Merch Quotes: A Step‑by‑Step Guide

When I first started offering custom merchandise for my clients, the quoting process was a nightmare. I would spend hours juggling spreadsheets, calculating shipping, and sending back emails with “please confirm.” I decided to automate it, and the difference was immediate: quotes were ready in seconds, errors dropped, and my clients were happier.

Below is a proven workflow that you can copy and paste into your own system. It uses only widely‑available tools and requires minimal coding knowledge.

---

## 1. Gather the Essentials

| Field | Why It Matters | Typical Format |
|-------|----------------|----------------|
| **Product ID** | Uniquely identifies the item. | 5‑digit numeric code (e.g., 01234) |
| **Quantity** | Needed for bulk‑discount logic. | Integer (e.g., 50) |
| **Unit Price** | Base cost per item. | Decimal, two‑decimal places (e.g., 15.99) |
| **Print Area** | Determines ink usage. | Square‑inches (e.g., 12.5) |
| **Shipping Zone** | Affects shipping rate. | Code (e.g., “US‑East”) |
| **Tax Rate** | Required for compliance. | Decimal percentage (e.g., 7.25%) |
| **Discount Code** | Optional promotional discount. | Alphanumeric (e.g., “SUMMER20”) |

> **Tip:** Store these values in a single CSV file that your system can read each time a quote is requested. Keep the file updated whenever a product or price changes.

---

## 2. Build the Quote Engine

### 2.1. Set Up the Spreadsheet

1. **Open a new Google Sheet.**  
2. Create the following columns: `Product ID`, `Quantity`, `Unit Price`, `Print Area`, `Shipping Zone`, `Tax Rate`, `Discount Code`, `Subtotal`, `Discount`, `Tax`, `Shipping`, `Total`.

3. **Use formulas** to calculate each line:
   - `Subtotal` = `Quantity` × `Unit Price`
   - `Discount` = IF(`Discount Code` = “SUMMER20”, `Subtotal` × 0.20, 0)
   - `Tax` = (`Subtotal` – `Discount`) × `Tax Rate`
   - `Shipping` = Custom formula based on `Shipping Zone` and `Print Area` (see below)
   - `Total` = `Subtotal` – `Discount` + `Tax` + `Shipping`

### 2.2. Shipping Rate Table

Create a hidden sheet named *ShippingRates* with columns: `Zone`, `Base Rate`, `Per Square‑Inch Rate`.

| Zone | Base Rate | Per Square‑Inch Rate |
|------|-----------|----------------------|
| US‑East | 5.00 | 0.05 |
| US‑West | 6.00 | 0.06 |
| EU | 8.00 | 0.07 |
| International | 12.00 | 0.10 |

In the main sheet, use `VLOOKUP` to pull the correct rates and calculate:

```excel
Shipping = VLOOKUP(Shipping Zone, ShippingRates!A:C, 2, FALSE) 
          + (Print Area * VLOOKUP(Shipping Zone, ShippingRates!A:C, 3, FALSE))
```

---

## 3. Automate with Google Apps Script

1. **Open Script Editor** (`Extensions → Apps Script`).
2. Paste the following skeleton:

```javascript
function onFormSubmit(e) {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sheet = ss.getSheetByName('Quotes');
  var lastRow = sheet.getLastRow();
  
  // Calculate totals automatically
  var range = sheet.getRange(lastRow, 1, 1, sheet.getLastColumn());
  range.calculate();
  
  // Send email to client
  var email = e.namedValues['Email'][0];
  var total = sheet.getRange(lastRow, sheet.getLastColumn()).getValue();
  MailApp.sendEmail(email, 'Your Merch Quote', 
                    'Your total is $' + total.toFixed(2) + '. Thank you!');
}
```

3. **Trigger the script** on form submission (`Edit → Current project's triggers → + Add Trigger → onFormSubmit → From spreadsheet → On form submit`).

Now, each time a client submits a quote request via a Google Form, the spreadsheet calculates everything instantly and sends an email with the final price.

---

## 4. Integrate with Your E‑Commerce Platform

If you use Shopify, WooCommerce, or another platform, you can export the quote data to a CSV and import it as a bulk order. Most platforms accept CSV uploads with columns matching the product SKU, quantity, and price.

Alternatively, use Zapier:

1. Trigger: *New Google Sheet Row*  
2. Action: *Create Order* in your e‑commerce platform  
3. Map fields: `Product ID` → `SKU`, `Quantity` → `Quantity`, `Total` → `Subtotal`.

This creates a “quote order” that you can later convert to a paid order.

---

## 5. One Honest Limitation

**Manual Rate Updates** – The shipping rates and discount codes live in a spreadsheet. If you have dozens of zones or frequent promotional changes, updating them manually can become tedious. Automating these updates would require a more advanced database or API integration, which is beyond the scope of this simple setup.

---

## 6. Wrap‑Up Checklist

- [ ] Store product data in a single CSV or Google Sheet.  
- [ ] Use formulas to compute subtotal, discount, tax, shipping, and total.  
- [ ] Automate with Google Apps Script to calculate and email the quote.  
- [ ] Export or integrate the quote into your e‑commerce platform.  
- [ ] Review shipping rate table quarterly to keep it accurate.

By following these steps, you’ll turn a time‑consuming manual quoting process into a quick, repeatable workflow that scales with your business. Happy quoting!
