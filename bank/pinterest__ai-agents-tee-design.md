# AI agents tee design

# AI Agents Tee Design

## Overview  
I create tee designs by pairing a generative AI agent with traditional graphic workflow tools. The process is repeatable, scalable, and works whether the AI model is updated or not, making the content evergreen for any future publication.

## Step‑by‑Step Workflow  

1. **Define the canvas**  
   - I set the design size to 3000 × 3000 px at 300 dpi. This resolution ensures crisp printing on both standard and premium tees.  
   - I create a new transparent PNG file in Photoshop (or the free alternative GIMP) to preserve the alpha channel for later layer work.

2. **Gather reference material**  
   - I collect 5–7 visual references that capture the style I want (e.g., minimalist line art, vintage badge, bold typographic).  
   - I store these images in a dedicated “References” folder on my cloud drive for easy access.

3. **Craft the AI prompt**  
   - I write a concise prompt that specifies subject, style, color palette, and composition. Example:  
     ```
     "A stylized mountain range silhouette, flat vector style, limited to three colors: teal, charcoal, and white, centered composition, no text"
     ```  
   - I keep the prompt under 20 words to reduce ambiguity and improve consistency across runs.

4. **Generate the base image**  
   - I use Midjourney (v5) with the “--ar 1:1” aspect ratio flag to match the canvas size.  
   - I run the prompt three times, saving each output as a separate PNG file. This gives me variation without extra manual editing.

5. **Select and refine**  
   - I open the three outputs in Photoshop and choose the one with the strongest visual balance.  
   - I mask out any unwanted background elements, adjust hue/saturation, and apply a subtle drop shadow to add depth.  
   - I keep the refinement steps under 10 minutes per design to maintain efficiency.

6. **Add branding or typography (optional)**  
   - If the tee includes a brand name or slogan, I add it using a vector‑based font in Illustrator.  
   - I set the text color to one of the palette colors and align it to the lower third of the design, respecting the 30 % negative space rule.

7. **Export for production**  
   - I export the final artwork as a PNG with a transparent background and embed an ICC profile (sRGB).  
   - I also generate a 1‑inch‑high JPG preview for the marketplace listing, ensuring the file size stays under 2 MB.

8. **Upload to a print‑on‑demand platform**  
   - I create a new product listing on Printful (or Teespring).  
   - I attach the PNG file, select the “unisex premium cotton tee” option, and set the retail price.  
   - I schedule the listing to go live immediately, but the design itself remains unchanged for future use.

## Tools & Numbers at a Glance  

| Task | Tool | Key Setting | Time Spent |
|------|------|-------------|------------|
| Canvas creation | Photoshop / GIMP | 3000 × 3000 px, 300 dpi, transparent | 2 min |
| AI generation | Midjourney (v5) | --ar 1:1, 3 variations | 5 min |
| Image masking & color tweak | Photoshop | Layer masks, Hue/Saturation | 8 min |
| Typography (optional) | Illustrator | Vector text, 30 % negative space | 4 min |
| Export & upload | Printful dashboard | PNG (transparent), sRGB | 3 min |

## Honest Limitation / Trade‑off  
The biggest trade‑off is originality versus speed. While AI agents can churn out dozens of variations in minutes, the resulting designs often lean on common visual tropes that have been over‑used in AI‑generated art. To mitigate this, I manually edit each output, introducing custom line work or hand‑drawn elements that break the generic pattern. This extra manual step adds about 10 minutes per design but preserves a unique aesthetic that differentiates the tee in a crowded market.

## Closing Note  
By structuring the workflow around concrete dimensions, repeatable prompt syntax, and a limited set of professional tools, I produce tee designs that remain viable long after the AI model’s release cycle changes. The process is transparent, reproducible, and adaptable, making it a reliable backbone for an evergreen AI‑driven apparel business.
