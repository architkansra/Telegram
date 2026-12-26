# Automation merch quote

# Automating Your Merchandise Quote System: A Step‑by‑Step Guide

When I first started selling custom apparel, each quote was a manual back‑and‑forth of emails, spreadsheets, and endless calculations. The process ate up hours that could have been spent designing or marketing. After testing a handful of tools, I built a reliable, fully automated quoting workflow that now handles dozens of requests daily with just a few clicks. Below is the exact setup I use, the numbers that keep it running smoothly, and the one limitation you’ll need to plan for.

---

## Why Automate?

| Manual Quote Process | Automated Quote Process |
|----------------------|--------------------------|
| 10–15 minutes per request (data entry, price lookup, email) | < 2 minutes per request (auto‑filled form, instant price) |
| High error rate (mistyped SKUs, math errors) | 0 % calculation errors (formulas locked) |
| Inconsistent branding (varying email templates) | Consistent, on‑brand PDFs every time |
| Bottleneck during peak demand | Scalable to any volume (limited only by your server) |

If those numbers sound familiar, automating your quote workflow will free up valuable time and eliminate costly mistakes.

---

## The Tool Stack

1. **Google Sheets** – Central price database (SKU, base cost, profit margin, shipping tiers).  
2. **Typeform** – Customer‑facing questionnaire (product selections, quantities, custom artwork upload).  
3. **Zapier** – Connects Typeform responses to Google Sheets, generates a PDF, and emails the quote.  
4. **Docupilot** – Template engine for the quote PDF (logo, line items, totals, terms).  
5. **Gmail** – Sends the final quote with a single, pre‑written message.

All of these tools have free tiers sufficient for a small‑to‑medium shop; the paid plans unlock higher task limits and API access for larger operations.

---

## Step‑by‑Step Implementation

### 1. Build a Master Price Sheet
- Open a new Google Sheet titled *Merch Prices*.
- Columns: `SKU`, `Product Name`, `Base Cost`, `Profit %`, `Shipping Tier`, `Total Cost`.
- In `Total Cost`, use the formula:  
  ```excel
  =B2 * (1 + D2/100) + VLOOKUP(E2, Shipping!A:B, 2, FALSE)
  ```  
  This adds your desired profit margin and pulls the correct shipping charge from a separate *Shipping* tab.
- Freeze the header row and protect the sheet to prevent accidental edits.

### 2. Design the Quote Form in Typeform
- Create fields for:
  - **Name & Email** (short text)
  - **Select Product** (dropdown linked to `SKU` values)
  - **Quantity** (number)
  - **Upload Artwork** (file upload)
  - **Special Instructions** (paragraph)
- Enable *Logic Jumps* so that only relevant product options appear based on previous answers.
- Turn on *Auto‑Calculate* to display an estimated subtotal (optional, but useful for the customer).

### 3. Connect Typeform → Google Sheets via Zapier
- **Trigger:** *New Entry* in your Typeform.
- **Action 1:** *Find Row* in Google Sheets where `SKU` matches the selected product.
- **Action 2:** *Create Row* in a secondary sheet called *Quotes Log* with:
  - Customer details
  - SKU, quantity
  - `Total Cost` (lookup from the master sheet) × quantity
  - Timestamp (Zapier automatically adds this)
- **Action 3:** *Run Formatter* to calculate the final total (including any bulk‑discount rules you set, e.g., 5 % off for orders > 50 units).

### 4. Generate the Quote PDF with Docupilot
- In Docupilot, design a template:
  - Header with your logo and contact info.
  - Table that merges the *Quotes Log* row (product, qty, unit price, line total).
  - Grand total, payment terms, and a QR code linking to your checkout page.
- In Zapier, add a *Create Document* step that pulls data from the *Quotes Log* row and produces a PDF stored in Google Drive.

### 5. Email the Quote Automatically
- Final Zapier step: *Send Email* via Gmail.
  - To: `{Email}` from the Typeform entry.
  - Subject: “Your Custom Merchandise Quote – {Date}”
  - Body: Pre‑written, friendly copy (e.g., “Thanks for reaching out! Please find your quote attached. Let me know if you’d like any adjustments.”)
  - Attachment: PDF generated in the previous step.

### 6. Test the Whole Flow
- Submit a test entry in Typeform.
- Verify that:
  1. The correct row appears in *Quotes Log*.
  2. The PDF contains accurate pricing and branding.
  3. The email lands in the inbox with the proper attachment.
- Repeat with different SKUs and quantities to ensure the formulas scale.

---

## Scaling Tips

| Need | Solution |
|------|----------|
| **Higher request volume** | Upgrade Zapier to a higher task plan or move to Integromat (Make) for unlimited operations. |
| **Custom pricing rules** | Add a *Pricing Rules* sheet and use `IF` statements in Google Sheets to apply discounts or surcharges before the Zap reads the data. |
| **Multiple currencies** | Include a `Currency Rate` column in the master sheet and multiply the `Total Cost` by that rate in the Zapier formatter step. |
| **Brand‑specific PDFs** | Duplicate the Docupilot template per brand and select the appropriate one in Zapier using a conditional step. |

---

## The One Trade‑off You Must Accept

Automation removes manual errors, but it also reduces the personal touch of a hand‑crafted quote. Customers who appreciate a bespoke, conversational approach may feel the process is too “robotic.” To mitigate this, I schedule a brief follow‑up call (or a personalized email) after the quote is sent. This hybrid model retains efficiency while preserving the human connection that drives repeat business.

---

## Quick Recap Checklist

- [ ] Master price sheet set up with protected formulas.  
- [ ] Typeform questionnaire built with logic jumps.  
- [ ] Zapier workflow linking Typeform → Google Sheets → Docupilot → Gmail.  
- [ ] Docupilot template styled with your brand assets.  
- [ ] Test runs completed for every product variant.  
- [ ] Follow‑up process defined to add a personal touch.

By implementing this workflow, you’ll turn a time‑draining task into a seamless, repeatable system that scales with your business. The initial setup takes a few hours, but the payoff is a reliable quoting engine that works
