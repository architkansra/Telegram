# Automation merch quote

# Automation Merch Quote

I create automation merch quotes for print‑on‑demand products such as t‑shirts, mugs, and phone cases. My workflow begins with a blank canvas sized 1080 × 1080 px in Canva Pro. I select a bold sans‑serif font, set the text size to 120 pt, and choose a high‑contrast color palette—black text on a white background with a teal accent line. The quote reads “Automation is the silent engine of profit,” and I keep the message under 30 characters to ensure legibility on small items.

Next, I export the design as a PNG with a transparent background and upload it to Printful. I set the product price at $19.99 for a t‑shirt, which yields a net profit of roughly $8 per sale after Printful’s base cost of $11.99. For mugs, I price at $14.99, netting about $6 profit per order. I track performance in a Google Sheet, logging units sold, profit per item, and conversion rate from pin view to purchase.

To streamline the process, I use a custom script in Zapier that automatically creates a new design folder in Google Drive whenever a new quote request is submitted through a Typeform. The script then triggers Canva’s API to generate the 1080 × 1080 px file using a pre‑saved template, eliminating manual steps and reducing creation time to under 5 minutes per quote.

**Limitation and trade‑off**  
The main trade‑off is the need for high‑contrast text to remain readable on small products, which limits the amount of wording I can include. Simpler, shorter quotes increase versatility but may reduce the perceived value of the message. Balancing concise copy with visual impact is essential for consistent sales.
