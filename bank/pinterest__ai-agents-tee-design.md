# AI agents tee design

# AI‑Powered Tee Design Workflow

## Overview  
I design AI agents tee graphics that can be printed on demand without relying on dated trends. The process is built around a repeatable, concrete workflow that yields a high‑resolution, print‑ready file every time.

## Materials & Tools  
- **Canvas size:** 3000 × 3000 px at 300 DPI (ideal for most print‑on‑demand services).  
- **AI image generator:** Midjourney (or Stable Diffusion) with a prompt‑tuning step.  
- **Upscaling tool:** Topaz Gigapixel AI (2× upscale).  
- ** raster editor:** Adobe Photoshop (or GIMP).  
- **Export format:** PNG‑24 with transparent background.  
- **Print‑on‑demand platform:** Printful (requires 3000 × 3000 px PNG).  

## Step‑by‑Step Process  

1. **Gather reference material**  
   - Collect 10 high‑quality images that capture the style, color palette, and composition you want for the tee.  
   - Save them in a folder named “Tee_References”.

2. **Craft the prompt**  
   - Write a concise prompt that encodes the visual goal. Example:  
     `minimalist mountain landscape, pastel palette, flat vector style, centered composition, high contrast`.  
   - Include style cues from the reference images (e.g., “soft gradients”, “clean lines”).

3. **Generate AI variations**  
   - Run the prompt in the AI generator to produce 4 distinct outputs.  
   - Keep the seed constant across runs to maintain consistency.

4. **Select the strongest composition**  
   - Choose the image that best balances visual interest and printable clarity.  

5. **Upscale to final resolution**  
   - Feed the chosen image into Topaz Gigapixel AI and apply a 2× upscale.  
   - Verify that the upscaled file remains crisp at 300 DPI; adjust sharpening if needed.

6. **Fine‑tune colors in Photoshop**  
   - Open the upscaled file.  
   - Use the “Selective Color” adjustment to match a specific Pantone reference (e.g., Pantone 1655C for a warm orange).  
   - Ensure the background is fully transparent (delete any stray white pixels).  

7. **Export the final asset**  
   - Save the file as PNG‑24 with a transparent background.  
   - Double‑check the dimensions: exactly 3000 × 3000 px, 300 DPI.  

8. **Upload to the print‑on‑demand service**  
   - Log into Printful, create a new tee design, and upload the PNG.  
   - Position the graphic within the printable area (typically centered, 8 inches wide).  
   - Generate a mockup to confirm placement and color fidelity.

## Honest Limitation / Trade‑off  
AI generators can unintentionally incorporate copyrighted motifs from the training data, requiring manual review of each output. This extra verification step adds time to the workflow, but it safeguards against legal issues and ensures the final tee design is original.

---  

This workflow delivers a repeatable, high‑quality tee design pipeline that works whether the content is read tomorrow or months later, without reliance on fleeting trends or temporal references.
