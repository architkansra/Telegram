# Automation merch quote

# Automating Your Merch Quote for Pinterest Design Pins

I’ve built a repeatable workflow that turns a simple quote into a ready‑to‑publish Pinterest pin and a sellable product on Printful. Below is the exact process I follow, with the tools, numbers, and steps that keep the system running without manual tweaks.

## 1. Pick a Niche Product  
I start with a single product type to keep the automation focused. My most reliable choice is a 12 oz ceramic mug because Printful’s API supports it natively and the profit margin stays consistent.

## 2. Create a Canva Pro Template  
- **Canvas size:** 1080 × 1080 px (optimal for Pinterest).  
- **Brand kit:** I use Canva’s Brand Kit to lock in fonts (Montserrat Bold for the quote, Montserrat Regular for the subtitle) and colors (hex #2C3E50 for background, #E74C3C for accent).  
- **Saves:** The template file is stored in a folder named “Mug Quotes” and takes about 5 minutes to duplicate for each new design.

## 3. Set Up a Google Sheet Data Source  
The sheet contains three columns:  

| SKU | Quote Text | Image URL |
|-----|------------|-----------|
| MUG001 | “Coffee fuels ideas” | https://mybucket.s3.amazonaws.com/mug‑coffee.jpg |

I keep the sheet in the root of my Google Drive and share read‑only access with Zapier.

## 4. Automate Design Generation with Zapier  
- **Trigger:** “New Row” in Google Sheets.  
- **Action 1:** “Find Template” in Canva (uses the folder ID).  
- **Action 2:** “Create Design” in Canva, mapping the Quote Text to the text box and the Image URL to the background layer.  
- **Action 3:** “Export PNG” – the file is saved to a Dropbox folder named “Canva‑Exports”.  

This chain runs in under a minute per row, freeing me from opening Canva manually.

## 5. Auto‑Upload to Printful via API  
I use Printful’s REST API (Python script run by a scheduled AWS Lambda). The script:  

1. Reads the PNG from Dropbox.  
2. Calls `POST /api/xxx/printful/v1/mockups` to create a mockup for SKU MUG001.  
3. Retrieves the product ID and automatically sets the retail price:  

```
cost = 8.50
target_margin = 0.60
price = round(cost / (1 - target_margin), 2)   # → 19.99
```

The script then pushes the mockup to the “Mugs” catalog, making the product live on Printful without any manual clicks.

## 6. Write SEO‑Optimized Pin Copy  
I keep a short template in the same Google Sheet:

```
Title: {Quote Text} – Minimalist {Product Type}
Description: {Quote Text}. Perfect for {target audience}. Available on {Platform}. #minimalist #coffee #giftideas
```

For “Coffee fuels ideas”, the description becomes:

> Coffee fuels ideas. Perfect for remote workers. Available on Printful. #minimalist #coffee #giftideas

The copy includes three high‑volume keywords and stays under 500 characters, which Pinterest favors.

## 7. Schedule the Pin with Tailwind  
- **Tool:** Tailwind’s queue feature.  
- **Frequency:** 5 pins per week, spaced evenly across Monday, Wednesday, Friday, Saturday, and Sunday.  
- **Timing:** I set the queue to publish at 9 AM in the viewer’s local time zone (Tailwind handles the conversion).  

The scheduler pulls the PNG from Dropbox, uses the SEO copy, and adds the product URL (Printful’s direct link to the mug). No manual upload required.

## 8. Monitor Performance  
I check Pinterest analytics weekly and
