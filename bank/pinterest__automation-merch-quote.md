# Automation merch quote

# Automating Your Merchandise Quotation Process: A Step‑by‑Step Guide

When I first started selling custom apparel, the quoting phase was a nightmare. Every time a client sent an email with a design, I had to manually calculate fabric costs, print fees, labor, and shipping, then draft a price in a spreadsheet, reply, and hope I didn’t miss a detail. It was time‑consuming, error‑prone, and left me feeling like a part of the process was lost in the shuffle. 

I decided to automate the entire quoting workflow. Below is the exact roadmap I used to turn a chaotic, manual system into a streamlined, repeatable process that delivers accurate quotes in minutes. Follow these steps and you’ll free up hours each week while giving your clients a professional, instant response.

---

## 1. Gather Your Cost Data

| Item | Typical Cost | Notes |
|------|--------------|-------|
| Fabric per yard | $12 | Depends on material; use average if you have many suppliers |
| Printing per shirt | $5 | Includes ink, setup, and operator time |
| Labor per hour | $20 | Estimate based on staff wage plus benefits |
| Shipping per unit | $3 | Use flat rate or calculate via carrier API |

*Tip:* Store these figures in a single Google Sheet or Airtable base. Use a dedicated column for “Unit Cost” and another for “Markup %.” That way you can adjust one number, and everything updates automatically.

---

## 2. Build a Simple Quote Form

### Tool: Google Forms + Sheet Integration

1. **Create a form** that asks for:
   - Customer name and contact
   - Quantity (e.g., 10, 20, 50)
   - Product type (t‑shirt, hoodie, tote)
   - Print details (color, location, number of colors)
   - Shipping destination (city, ZIP)

2. **Link the form to a Google Sheet** where each submission populates a new row.

3. **Add hidden columns** that will store calculated fields (see next section).

---

## 3. Automate the Calculation

### Tool: Google Sheets formulas + Apps Script

1. **Calculate Base Cost**  
   ```excel
   =Quantity * (FabricCost + PrintCost + LaborCost)
   ```

2. **Add Shipping**  
   ```excel
   =BaseCost + Quantity * ShippingPerUnit
   ```

3. **Apply Markup**  
   ```excel
   =ShippingCost * (1 + MarkupPercent)
   ```

4. **Round to Two Decimals**  
   ```excel
   =ROUND(Formula, 2)
   ```

5. **Generate Quote Summary**  
   ```excel
   ="Quote for "&Quantity&" "&Product&": $"&TotalCost
   ```

6. **Trigger Email** – Use Apps Script to send an email automatically:

   ```javascript
   function sendQuote(e) {
     var email = e.namedValues['Email'][0];
     var subject = 'Your Custom Merchandise Quote';
     var body = 'Hi '+e.namedValues['Name'][0]+',\n\n' + e.namedValues['QuoteSummary'][0] + '\n\nThank you!';
     MailApp.sendEmail(email, subject, body);
   }
   ```

   Attach the script to the form’s “On form submit” trigger.

---

## 4. Test with a Sample Order

| Quantity | Product | Print Details | Shipping | Base Cost | Markup (15%) | Final Quote |
|----------|---------|---------------|----------|-----------|--------------|-------------|
| 25 | T‑shirt | Front, 2 colors | 100 mi | $425 | $63.75 | **$488.75** |

Run through several scenarios (different products, high quantity, international shipping) to confirm that the formulas hold up.

---

## 5. Add a Quick‑Reply Template

Keep the email copy consistent:

```
Subject: Your Custom Merchandise Quote

Hi {{Name}},

Thanks for your interest! Here’s the quote for your {{Quantity}} {{Product}} order:

- Fabric: ${{FabricCost}}
- Print: ${{PrintCost}}
- Labor: ${{LaborCost}}
- Shipping: ${{ShippingCost}}
- **Total: ${{TotalCost}}**

Let me know if you’d like to proceed or have any questions.

Best,
{{YourName}}
```

Use merge tags ({{…}}) in the script to insert the calculated values.

---

## 6. Monitor and Refine

1. **Track response times** – Set a goal of delivering quotes within 5 minutes of form submission.
2. **Collect feedback** – Ask clients if the quote met their expectations. Adjust markup or cost assumptions accordingly.
3. **Update cost sheet quarterly** – Material prices fluctuate; keep the cost base current.

---

## Honest Limitation

The biggest trade‑off is **initial setup time**. Building the form, sheet, and script can take 3–5 hours, especially if you’re new to Apps Script. However, once the system is live, it handles all subsequent quotes automatically, saving at least 30 minutes per order. If you have a very niche product line with fluctuating custom costs, you may need to tweak the formulas regularly, but that’s a small price for the automation benefits.

---

## Bottom Line

By consolidating cost data, creating a responsive form, automating calculations with Google Sheets, and sending instant email replies, you transform a tedious, manual quoting process into a fast, error‑free workflow. The time you save can be redirected to design, marketing, or scaling your business—exactly what you want from automation.
