# AI agents tee design

# AI Agent Tee Design

I design t‑shirts using AI agents as a core part of my workflow. Below is the full process I follow, with the tools, numbers, and trade‑offs that keep the output reliable for any future publication.

## 1. Define the brief  
- **Theme**: Choose a clear concept (e.g., “retro robotics”, “minimalist nature”).  
- **Audience**: Identify the buyer group (young adults, hobbyists, professionals).  
- **Constraints**: Limit to 4–5 colors, 12 × 12 inches maximum size, and specify the printing method (DTG, screen print, or sublimation).

## 2. Prompt engineering  
- **Tool**: Midjourney (v5) or Stable Diffusion XL.  
- **Prompt template**: “A [theme] illustration, flat style, limited palette of [color count] colors, centered composition, no background, suitable for screen printing.”  
- **Iterations**: I generate 8 variations, then select the strongest 2 for refinement.  

## 3. Refinement loop  
- **Tool**: Photoshop (or GIMP) for pixel‑level tweaks.  
- **Steps**:  
  1. Upscale the chosen image to 300 DPI using a dedicated upscaler (e.g., Topaz Gigapixel).  
  2. Remove any unintended elements (extra text, background shapes).  
  3. Adjust contrast so the design stays legible on dark fabrics.  

*Trade‑off*: The AI sometimes adds subtle background gradients that look great on screen but print poorly on dark garments, requiring manual masking.

## 4. Vector conversion  
- **Tool**: Adobe Illustrator (or the free Inkscape).  
- **Process**:  
  1. Import the cleaned PNG.  
  2. Use the “Image Trace” function with “High Fidelity Photo” preset.  
  3. Simplify paths to keep the file under 200 KB, which speeds up the upload to the print provider.  

## 5. File preparation for print  
- **Resolution**: 300 DPI for raster, 300 ppi for vector.  
- **Color mode**: CMYK for screen printing, RGB for DTG.  
- **Layers**: Keep each color on a separate layer; I cap the number of layers at 5 to avoid complexity.  
- **Export**: Save as PDF (press‑ready) and as PNG (transparent) for quick mock‑ups.  

## 6. Test print and feedback  
- I order a single sample from the printer, compare the physical colors to my on‑screen proof, and note any shifts.  
- Adjust the CMYK values accordingly and re‑export.  

## 7. Upload and publish  
- **Platform**: My own storefront (Shopify) with the “Printful” integration.  
- **Description**: Use the same brief language (“Limited‑edition tee featuring a stylized AI agent, 4‑color screen print”).  
- **Pricing**: Base cost + 40 % markup, ensuring a healthy margin after production fees.  

### Summary of workflow metrics  
- **Time per design**: ~4 hours (2 h prompt, 1 h refinement, 30 min vector, 30 min file prep, 30 min test).  
- **Cost of tools**: Midjourney subscription $30/month, Photoshop $20/month, Illustrator $25/month (total ≈ $75).  

## Honest limitation  
While AI accelerates concept generation, it can produce unexpected color shifts when the design is printed on darker fabrics, meaning I must manually edit the file before sending it to the printer. This extra step adds time but preserves print quality.  

By following these concrete steps, I consistently deliver AI‑driven tee designs that look sharp on screen and translate well to fabric, regardless of when the content is accessed.
