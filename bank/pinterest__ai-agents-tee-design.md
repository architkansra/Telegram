# AI agents tee design

# AI Agents Tee Design

## Overview  
I create tee designs by pairing a generative AI agent with manual refinement. The process is repeatable, scalable, and works for any niche without relying on fleeting trends.

## Tools & Setup  
- **AI agent:** Midjourney (v5) or Stable Diffusion XL, accessed via Discord or a local UI.  
- **Graphics editor:** Adobe Photoshop 2023 or the free alternative GIMP.  
- **Export settings:** 4500 × 5400 px, 300 dpi, PNG with transparent background.  
- **Print provider:** Printful or a similar on‑demand service that accepts PNG files.

## Step‑by‑Step Workflow  

1. **Define the brief**  
   I write a one‑sentence concept, e.g., “minimalist mountain silhouette with a single line of text.”  
   I note the target audience (e.g., “outdoor enthusiasts”) and the maximum number of colors (usually 2–3) to keep production costs low.

2. **Gather reference material**  
   I create a mood board in Pinterest (or a local folder) containing 8–12 images that capture the desired style: line art, flat colors, negative space, etc.  
   This step ensures the AI prompt aligns with a concrete visual language.

3. **Craft the prompt**  
   I structure the prompt with these elements:  
   - Subject description (e.g., “silhouette of a mountain range”)  
   - Style cue (e.g., “flat vector style, limited palette”)  
   - Composition rule (e.g., “centered, ample negative space”)  
   - Technical constraints (e.g., “transparent background, 4500 × 5400 px”)  

   Example prompt:  
   ```
   silhouette of a mountain range, flat vector style, limited to 3 colors, centered composition, ample negative space, transparent background, 4500x5400px, high contrast
   ```

4. **Generate the draft**  
   I run the prompt 4–5 times, adjusting one variable per iteration (e.g., color count, angle).  
   I keep the best result and note the seed number for reproducibility.

5. **Upscale & refine**  
   - If the AI output is below 300 dpi, I use the built‑in upscaler (Midjourney “U” or Stable Diffusion “Upscale” tool) to reach the required resolution.  
   - I open the PNG in Photoshop, remove any unwanted artifacts, and adjust contrast to ensure crisp edges for printing.

6. **Color separation**  
   For screen‑printed tees, I convert the image to a limited palette (2–3 colors) using Photoshop’s “Image > Mode > Indexed Color.”  
   I verify that each color channel aligns with the printer’s specifications (e.g., Pantone match).

7. **Export for production**  
   I export the final file as PNG‑24 with transparency, confirming the dimensions are exactly 4500 × 5400 px.  
   I also save a PDF version with CMYK colors for direct‑to‑garment printers that require it.

## Concrete Example  
For a “wildlife” themed tee, I:  
- Set the brief: “stylized owl silhouette with bold typography.”  
- Ran 6 prompts, varying “line art” vs. “filled silhouette.”  
- Chose the 4th iteration (seed 123456789) which gave a clean outline with 2 colors.  
- Upscaled to 4500 × 5400 px, removed a stray pixel line, and indexed the image to 2 colors (black and forest green).  
- Exported PNG and uploaded to Printful; the final cost per shirt was $9.50 including shipping.

## Honest Limitation / Trade‑off  
The biggest trade‑off is **color fidelity**. AI‑generated images often contain gradients or subtle shading that cannot be reproduced accurately with a limited screen‑printing palette. I must simplify the design, which can reduce visual impact. This constraint is unavoidable when using on‑demand printing services that require a fixed number of inks.

## Summary  
By following a repeatable sequence — brief definition, reference collection, precise prompting, iterative generation, upscaling, manual cleanup, color separation, and proper export — I produce tee designs that are ready for immediate production. The workflow balances automation with hands‑on refinement, ensuring each design meets technical specifications while staying true to the original concept.
