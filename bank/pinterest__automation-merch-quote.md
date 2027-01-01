# Automation merch quote

# Automating Your Merch Quote Process: A Step‑by‑Step Blueprint

I’ve spent years juggling spreadsheets, emails, and endless back‑and‑forth with clients trying to nail down the price of a custom t‑shirt, hoodie, or tote bag. The turning point for me was building a fully automated quote workflow that delivers accurate numbers in seconds—no more manual calculations, no more missed opportunities. Below is the exact system I use, complete with the tools, numbers, and a candid note about its biggest trade‑off.

---

## 1. Map Out Your Cost Structure (The Foundation)

| Item                | Typical Cost* | My Markup | Final Price |
|---------------------|--------------|-----------|-------------|
| Blank tee (S‑XL)    | $8.00        | 30 %      | $10.40      |
| Print on front      | $2.00        | —         | $2.00       |
| Shipping (US)       | $5.00        | —         | $5.00       |
| **Total per unit**  | —            | —         | **$17.40**  |

\*Numbers are averages from my print‑on‑demand partner (Printful). Adjust them to match your supplier.

**Why it matters:** All downstream automation pulls from this master table, so any change in cost or markup instantly ripples through every quote.

---

## 2. Choose the Right Stack

| Tool | Role | Why I Pick It |
|------|------|----------------|
| **Google Sheets** | Master cost table & formula engine | Cloud‑based, easy to share, live formulas |
| **JotForm** (or **Typeform**) | Front‑end order form for clients | Drag‑and‑drop UI, embeds on any site |
| **Zapier** (or **Make**) | Automation hub that glues everything together | No‑code triggers & actions, 1,000+ app connections |
| **Gmail** (or **Outlook**) | Quote delivery | Instant email, can attach PDF |
| **PDFMonkey** (or **Docupilot**) | PDF generation from sheet data | Turns a row into a polished quote document |

All of these have free tiers that cover the basics; you can upgrade as volume grows.

---

## 3. Build the Quote Spreadsheet

1. **Create a new Google Sheet** called “Merch Quote Engine”.  
2. **Tab 1 – Catalog**: List every product SKU, base cost, print cost, and default markup.  
   ```excel
   =B2*(1+$C$1)   // B = base cost, C1 = markup % (e.g., 0.30)
   ```  
3. **Tab 2 – Quote Builder**: Pull data from the catalog using `VLOOKUP`.  
   ```excel
   =VLOOKUP(E2, Catalog!A:D, 4, FALSE)   // E2 = selected SKU
   ```  
4. **Add columns for quantity, shipping, tax (7 % sales tax example), and total:**  
   ```excel
   =D2*F2 + G2 + (D2*F2*0.07)   // D = unit price, F = qty, G = shipping
   ```
5. **Protect the sheet** so only you (or trusted staff) can edit the cost rows.

---

## 4. Capture Client Input with a Form

1. In JotForm, create fields for:
   - **Contact name & email**  
   - **Product selection** (dropdown linked to your SKU list)  
   - **Quantity** (number)  
   - **Custom notes** (optional)

2. Enable **Webhooks** in JotForm and point them to Zapier’s “Catch Hook” trigger.

---

## 5. Wire the Automation (Zapier)

1. **Trigger:** *New Submission* → JotForm webhook.  
2. **Action 1:** *Lookup Spreadsheet Row* → Google Sheets, find the SKU in **Catalog**.  
3. **Action 2:** *Create New Row* → Append the client’s data to **Quote Builder** (Sheets will auto‑calc the total).  
4. **Action 3:** *Generate PDF* → PDFMonkey uses a template that pulls the freshly added row.  
5. **Action 4:** *Send Email* → Gmail sends the PDF to the client with a friendly note:  
   > “Hi {{name}}, here’s your custom merch quote. Let me know if you’d like to move forward!”  

**Result:** Within seconds the client receives a professional, line‑item quote without any manual spreadsheet work.

---

## 6. Test, Refine, and Scale

- **Run a few test submissions** with dummy data. Verify the calculations, PDF formatting, and email deliverability.  
- **Add conditional logic** in Zapier if you need different shipping rates for international orders.  
- **Set up a Google Form** for internal use if you want a quick “quick‑quote” tool for phone calls.  

---

## 7. Honest Limitation: Technical Maintenance

The biggest trade‑off is the **ongoing technical upkeep**. Whenever your supplier updates product costs or introduces a new SKU, you must:

1. **Update the Catalog sheet** (or import a fresh CSV).  
2. **Refresh any dropdowns** in JotForm to reflect the new SKUs.  
3. **Re‑publish the PDF template** if field names change.

If you’re not comfortable editing formulas or managing API connections, you’ll need to invest a few hours each month or bring in a freelancer. The automation pays off quickly—once the system runs, the manual labor drops from hours per week to near‑zero—but it does demand that someone keep the data current.

---

## 8. Quick Reference Checklist

- [ ] Build **Catalog** sheet with up‑to‑date costs.  
- [ ] Set up **Quote Builder** formulas (unit price, tax, shipping, total).  
- [ ] Design a **client form** (JotForm/Typeform).  
- [ ] Connect **Zapier**: webhook → sheet lookup → row add → PDF → email.  
- [ ] Test **end‑to‑end** flow with a dummy order.  
- [ ] Schedule a **monthly audit** of supplier pricing.

---

### Final Thought

Automation isn’t about replacing
