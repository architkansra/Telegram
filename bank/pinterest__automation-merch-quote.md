# Automation merch quote

# Automation Merch Quote

I design print‑on‑demand merch quotes that can be built entirely with automated tools while still feeling handcrafted. Below is the exact workflow I follow, with the numbers and tools that keep the process repeatable.

## 1. Pick the product and canvas size  
I start with a standard unisex T‑shirt. The printable area is 12 × 16 inches. I set the canvas to 3000 × 4000 px at 300 dpi, which gives a high‑resolution file that scales without pixelation.

## 2. Define the quote length  
I keep the text under 25 characters to ensure readability on small items. For example: “Automate Your Income”. Counting spaces, this phrase is 21 characters, well within the limit.

## 3. Choose typography  
I use **Montserrat Bold** for impact. The font size is 180 pt for the T‑shirt canvas, which translates to roughly 1.5 inches high on the final print. I set line height to 1.2 × font size to give the text breathing room.

## 4. Set color palette  
The design uses three colors:  
- Text: #FFFFFF (pure white)  
- Background shape: #0A0A0A (deep charcoal)  
- Accent underline: #FF6F61 (coral)  

I lock these hex codes in the design file to avoid variation.

## 5. Layout with guides  
I add four margin guides: 0.5 inches on all sides. The text is centered both horizontally and vertically using the canvas guides. I also place a 0.25‑inch safety zone inside the margin to keep critical elements from being trimmed.

## 6. Export settings  
I export the final artwork as a PNG with a transparent background. The file size stays under 4 MB (typically 2.8 MB) while preserving 300 dpi quality. This ensures fast upload to POD platforms without sacrificing print fidelity.

## 7. Upload and automate pricing  
Using the POD platform’s API, I script a POST request that includes:  
- Image URL (the PNG I just uploaded)  
- Base cost: $12.00 per shirt  
- Desired profit margin: 40 %  

The calculation is:  
`price = base_cost / (1 - margin)` → `price = 12 / 0.6 = $20.00`.  
I round to the nearest dollar, resulting in a $21 listing price.

## 8. Test the final product  
I place a sample order, wait for delivery, and inspect the print. The white text pops against the charcoal background, and the coral underline remains crisp. The only shortcoming I notice is that the automated template lacks the slight texture of hand‑drawn lettering, so I sometimes add a subtle grain overlay in Photoshop to mimic that feel.

## 9. One honest limitation  
The main trade‑off is speed versus uniqueness. Automated templates let me produce dozens of designs in minutes, but they can feel generic. To counteract this, I allocate 10‑15 minutes per design to tweak kerning or add a hand‑styled flourish, which restores a personal touch without breaking the automation workflow.

---

By following these concrete steps — exact canvas dimensions, character limits, font specifications, color codes, margin guides, export parameters, API pricing logic, and a quick quality check — I create a reusable “Automation Merch Quote” that works whether it’s viewed today or months from now.
