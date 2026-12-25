# AI agents tee design

# AI Agents Tee Design

## Concept Selection  
I begin by picking a clear visual theme that translates well onto fabric. For this design I chose a minimalist AI agent silhouette with a single accent color. I sketch the idea on paper, then translate it into a short brief: “AI agent, neon blue accent, flat vector style, high contrast, centered composition.” This keeps the brief focused and avoids vague wording that could lead to inconsistent results.

## Prompt Engineering  
I craft a precise prompt for the image generator, including size and style cues:  

```
AI agent silhouette, neon blue accent line, flat vector design, minimalist, centered, white background, 1080x1080, high contrast, clean edges, --v 5 --ar 1:1 --q 2
```  

I use Midjourney for the first pass, then run the same prompt in Stable Diffusion with the “Euler a” sampler and a CFG scale of 7 to compare outputs. The prompt includes a negative clause to avoid unwanted elements: “no text, no background clutter, no photorealistic details.” This specificity reduces iteration cycles and keeps the generated image aligned with the brief.

## Generation & Selection  
I generate 8 variations per tool, then pick the one with the cleanest edges and most accurate color balance. The chosen image measures 4500 × 4500 px at 300 DPI, which matches the print‑ready resolution required by most POD services.

## Post‑Processing  
I import the selected PNG into Adobe Photoshop. Steps:  

1. Convert the color profile to CMYK to preview how neon blue will appear on fabric.  
2. Add a 0.125 in bleed around the canvas to prevent edge clipping.  
3. Verify that the central element stays at least 2 in from the shirt’s seam line when printed on a standard unisex tee (typically 15 in wide).  
4. Export a PNG with a transparent background for the POD platform and a PDF with bleed for the print provider.

## Upload & Listing  
I upload the PNG to Printful, selecting a white 100% cotton tee. I set the print area to 12 in × 12 in, centered, and choose a base price of $15.00, which yields a $6.00 profit per sale after the $9.00 production cost. I also create a matching social media preview at 1080 × 1080 px, using the same PNG but without the bleed, to keep the design consistent across channels.

## Quality Check  
I order a sample shirt, examine the print for color fidelity, edge sharpness, and placement accuracy. The neon blue appears slightly muted on the fabric, indicating a trade‑off between vibrant on‑screen colors and the limited gamut of textile printing. To compensate, I reduce the blue saturation by 10 % in the final PNG before upload.

## Limitation  
A key limitation is that the AI may misrender very fine text or intricate line work, so I keep any textual element to a bold, short tagline (e.g., “CODE”) and avoid delicate details that could blur after heat‑press transfer. This trade‑off sacrifices some visual complexity for reliable printing results.

## Iteration Loop  
If the sample shows any issues, I adjust the prompt — adding “high‑contrast edges” or “simplified line weight” — regenerate, and repeat the post‑processing steps. This iterative loop ensures the design stays consistent regardless of when the backup article is published.
