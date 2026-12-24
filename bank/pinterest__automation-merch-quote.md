# Automation merch quote

# Automating Your Merch Quote Process: A Practical Guide

When I first started selling custom apparel, every order felt like a mini project. I’d sketch a design, choose a print method, calculate material costs, and then draft a quote for the customer—all in my head and a spreadsheet. That chaos taught me one hard lesson: if you don’t automate the quoting workflow, you’ll spend more time on admin than on growing your brand. Below is the exact system I built, which reduces manual steps from 12 to 2 and cuts quote turnaround time from hours to minutes.

---

## 1. Map Your Quote Variables

Before you can automate, you need to know what data changes per order. Typical variables for merch quotes are:

| Variable | Example | Why it matters |
|----------|---------|----------------|
| Item type | T‑shirt, hoodie, mug | Different sizes, materials, and printing methods |
| Print area | Front, back, sleeve | Affects ink usage and cost |
| Color | White, black, pastel | Some colors cost more due to dye or base material |
| Quantity | 1, 10, 50, 100+ | Bulk discounts change per‑unit cost |
| Print method | DTG, screen, sublimation | Different equipment and setup fees |
| Shipping destination | Domestic, international | Variable shipping rates |

Write each variable on a sticky note and place it on a whiteboard. This visual map will guide the automation logic.

---

## 2. Build a Master Quote Sheet

I use Google Sheets because of its built‑in scripting and easy sharing. The sheet has three key tabs:

1. **`Pricing Engine`** – holds the raw cost data and formulas.
2. **`Quote Template`** – a pre‑formatted PDF layout.
3. **`Orders`** – the live feed of incoming requests.

### 2.1 Pricing Engine

| Item | Base Cost (USD) | Print Cost (USD) | Bulk Discount % |
|------|-----------------|------------------|-----------------|
| T‑shirt | 5.00 | 1.50 | 10 |
| Hoodie | 8.00 | 2.00 | 12 |
| Mug | 3.50 | 0.80 | 8 |

Add a column for shipping cost per destination, then use a nested `IF` formula to apply bulk discounts:

```excel
=IF(B2>=50, B2*(1-0.12), B2)
```

### 2.2 Quote Template

Using Google Docs’ “Template Builder” add placeholders (e.g., `{{CustomerName}}`, `{{TotalPrice}}`). Convert the final doc to PDF via the built‑in “Download as PDF” command.

### 2.3 Orders Tab

Columns:
- Order ID
- Customer Email
- Item
- Print Area
- Color
- Quantity
- Destination
- Status (Pending, Sent, Approved)

When a new row appears, it triggers the automation.

---

## 3. Automate With Zapier

Zapier acts as the middleman between the Orders tab, the Pricing Engine, and your email system. Create a Zap with the following steps:

1. **Trigger**: *New Spreadsheet Row* in Google Sheets (Orders tab).
2. **Action**: *Lookup Spreadsheet Row* in Pricing Engine to fetch base and print costs.
3. **Action**: *Formatter* → *Numbers* to calculate total cost:
   ```text
   Total = (Base + Print) * Quantity * (1 - BulkDiscount)
   ```
4. **Action**: *Google Docs* → *Create Document from Template* (Quote Template). Map placeholders to the corresponding order fields.
5. **Action**: *Google Drive* → *Upload File* to store the PDF in a folder named by Order ID.
6. **Action**: *Gmail* → *Send Email* to the customer with the PDF attached and a friendly message.

With this setup, a new order pops into the sheet, and within seconds a polished quote lands in the customer’s inbox.

---

## 4. Test and Iterate

- **Dry Run**: Input a handful of test orders with varying quantities and destinations. Verify that the PDF displays correct prices and that the email opens correctly.
- **Error Handling**: Add a Zap “Filter” step that checks for missing data (e.g., no Quantity). If any required field is blank, the Zap stops and sends you a notification.
- **Review**: Every week, audit the last 10 quotes to confirm pricing accuracy. Adjust the bulk discount percentages if you notice margin drift.

---

## 5. One Honest Limitation

Automation can’t replace human judgment for unusual requests—like custom artwork or special packaging. If a customer needs a non‑standard print area or a gift wrap option, you’ll still need to manually intervene. The best practice is to flag these orders in the spreadsheet and set a reminder to follow up personally.

---

## 6. Quick‑Start Checklist

| ✅ | Task | Tool |
|---|------|------|
| 1 | List all quote variables | Whiteboard |
| 2 | Create Pricing Engine | Google Sheets |
| 3 | Design Quote Template | Google Docs |
| 4 | Build Zapier workflow | Zapier |
| 5 | Test with sample orders | All tools |
| 6 | Set up weekly audit | Google Sheets |
| 7 | Train team on flagging special orders | Internal SOP |

---

### Final Thought

By turning a handful of manual calculations into a seamless, automated flow, I freed up three hours each week to focus on design and customer engagement. The key is to start small—automate the most repetitive part of the process—and then expand. Once you have the foundation, adding new product lines or shipping options is just a matter of updating the Pricing Engine and tweaking a few Zap steps. Happy automating!
