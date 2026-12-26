# Automation merch quote

# Automation Merch Quote

I built an end‑to‑end workflow that creates merch quotes automatically for my print‑on‑demand store. The system pulls product data from Airtable, runs a profit‑margin calculation, formats the quote in a Canva template via the Canva API, and saves the final PDF to Google Drive. Below is the step‑by‑step process I follow, with the exact tools and numbers I use.

## 1. Capture product specifications  
- **Tool:** Airtable base named “Merch Quote Engine.”  
- **Fields:** Product name (text), base cost (number), base price (number), desired profit margin (percentage), SKU (text), image URL (url).  
- **Example row:** “Unisex T‑Shirt – 5.00 (cost) – 35% (margin) – 12.99 (price).”  

## 2. Calculate the final quote  
- In Airtable, I add a formula field:  

```
final_price = base_cost + (base_cost * (profit_margin/100))
```

- For the example row, the formula yields:  

```
5.00 + (5.00 * 0.35) = 6.75
```

- I round the result to two decimals and display it in the “quote_text” field:  

```
“Unisex T‑Shirt – Cost: $5.00 | Margin: 35% | Final Price: $6.75”
```

## 3. Trigger the automation  
- **Tool:** Zapier.  
- **Trigger:** “New Record” in the Airtable base.  
- **Action 1:** Send the “quote_text” and image URL to a webhook.  

## 4. Populate the Canva template  
- **Tool:** Canva API (via a small Python script hosted on AWS Lambda).  
- **Script steps:**  
  1. Receive the webhook payload.  
  2. Download the image from the URL.  
  3. Use the Canva API to place the image and the quote text onto a pre‑designed “Merch Quote” template (size 1080 × 1080 px).  
  4. Export the design as a PDF.  

- **Output:** PDF file named “Quote_{{SKU}}.pdf”.  

## 5. Store the result  
- **Tool:** Google Drive.  
- **Action:** Zapier “Create File” action uploads the PDF to a folder called “Generated Quotes.”  

## 6. Verification step (optional)  
- I run a quick Python script that checks the PDF size (must be under 2 MB) and confirms the text is legible. If the check fails, the Zap pauses and sends me an email alert.

### Numbers I rely on  
- **Profit margin:** 30 %–40 % (adjust per product category).  
- **Base cost range:** $3.00–$12.00 (depends on material).  
- **Final price range:** $4.00–$18.00 (after margin).  
- **Processing time:** 2–4 seconds per quote from trigger to Drive upload.

## Honest limitation  
The workflow assumes a fixed shipping cost that I input manually; any change in carrier rates or destination zones requires me to update the cost field, otherwise the quoted profit may be inaccurate. This trade‑off keeps the automation simple but means I must stay on top of shipping price changes.
