# Automation merch quote

# Automated Merch Quote System: Build, Price, and Ship Without Manual Steps

I built an end‑to‑end automation that turns a customer request into a ready‑to‑ship merch quote with just a few clicks. The whole workflow runs on a handful of tools, each selected for reliability and ease of integration.

## 1. Capture the order  
I use a Google Form that asks for design text, color preference, and product type (t‑shirt, hoodie, mug). The form is set to send responses to a Zapier “New Form Entry” trigger. Zapier then pushes the data into a Google Sheet that serves as a staging area for the next steps.

## 2. Generate the design automatically  
The sheet feeds a Canva template that I created in advance. The template is 1200 × 1800 px with placeholders for text and a background color swatch set to #2C3E50. Using Zapier’s Canva “Create Design from Template” action, the text from the form is inserted, and the final PNG is saved to a Dropbox folder. This step typically takes under 30 seconds per order.

## 3. Upload to the print provider  
I have a Printful account linked to the same Zapier account. The “Upload File” action sends the PNG to Printful’s API, where I specify the product variant (e.g., unisex t‑shirt, SKU = PT‑SH‑001). Printful returns a product ID that I store back in the Google Sheet.

## 4. Calculate the quote  
A short Python script, triggered by Zapier’s “Webhooks by Zapier” step, pulls the base cost from Printful’s API (e.g., $12.50 for the t‑shirt). The script adds a 30 % margin, calculates the retail price ($16.25), and writes the quote back to the sheet. The margin can be adjusted in a single variable, so I can test different pricing strategies without changing the code.

## 5. Send the quote to the customer  
Zapier’s “Send Email” action uses a Gmail template that includes the product image, the calculated price, and a Stripe Checkout payment link. Stripe is set up with a product price of $16.25, and the email is dispatched automatically once the webhook confirms the design has been uploaded.

## 6. Fulfill the order  
When Stripe confirms payment, another Zapier step triggers Printful’s “Create Order” API call, using the product ID and the customer’s shipping address (collected in the Google Form). Printful then handles production, packaging, and shipping, and sends a tracking number back to the sheet.

## Numbers that matter  
- I process roughly 120 orders per week with this system.  
- Average end‑to‑end processing time is about 3 minutes from form submission to email delivery.  
- Zapier runs approximately 5,000 tasks per month across all steps, staying well within the free tier limits.  
- Printful’s API allows 100 requests per minute; my current traffic stays under 10 requests per minute, keeping the workflow smooth.

## Honest limitation / trade‑off  
The biggest trade‑off is the reliance on Printful’s API rate limit of 100 requests per minute. If a sudden surge of orders pushes me close to that ceiling, new quotes are temporarily queued, adding a few extra minutes to the processing time. To mitigate this, I batch the design uploads during low‑traffic periods, but that introduces a small delay between design creation and product listing.

Overall, this setup lets me offer
