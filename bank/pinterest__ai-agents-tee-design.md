# AI agents tee design

# Crafting AI Agent T‑Shirt Designs: A Practitioner’s Guide

I start every AI‑agent tee design by defining the core visual language that will instantly signal the concept to a viewer. My process is built around a handful of concrete steps, specific tools, and measurable specs that keep the workflow repeatable and the final product print‑ready.

## 1. Conceptual Sketch (Paper First)

- I draw the basic silhouette on a 8.5 × 11 in sheet of sketch paper using a 0.5 mm mechanical pencil.  
- I aim for a composition that balances a central figure (the AI agent) with a supporting element such as a circuit pattern or a data‑stream motif.  
- The sketch is deliberately simple; I keep line work to fewer than 15 major strokes to ensure scalability.

## 2. Digital Refinement (Vector)

- I import the scanned sketch into **Adobe Illustrator** and trace it with the Pen tool, converting the line art to a clean vector path.  
- I set the artboard to **12 × 12 in** at **300 dpi**, which translates to a 3600 × 3600 pixel canvas — standard for high‑resolution screen printing.  
- I lock the sketch layer, then create separate layers for each color channel (typically **4‑color process** or **5‑color spot** depending on the design complexity).

## 3. AI‑Assisted Texture Generation

- To add subtle texture that suggests circuitry without cluttering the design, I feed a short prompt into a generative model (e.g., a diffusion model) that outputs a 1024 × 1024 pixel texture tile.  
- I import the tile into Illustrator, set its blending mode to **Multiply**, and mask it to the areas where the AI agent’s “skin” meets the background.  
- This step gives the design a tactile feel while keeping the file size manageable.

## 4. Color Separation & Palette Selection

- I choose a **maximum of five spot colors** to keep printing costs low. My typical palette includes:  
  1. Black (100 % K)  
  2. Cyan (C)  
  3. Magenta (M)  
  4. Yellow (Y)  
  5. Metallic Silver (special spot)  
- I use the **Recolor Artwork** dialog to test each color against a simulated shirt color (white, heather gray, black) and confirm contrast ratios above **4.5:1** for readability.

## 5. Export for Production

- I export the final artwork as a **PDF/X‑1a** file with **CMYK** color profiles, embedded fonts, and all vector data intact.  
- For printers that require raster files, I also generate a **TIFF** at **300 dpi**, 12 × 12 in, with **no compression**.  
- I double‑check that the file contains **bleed** of 0.125 in on all sides to avoid white edges after trimming.

## 6. Physical Test Print

- I send the PDF to a local screen‑printing shop that uses **water‑based inks**.  
- I request a **single‑color proof** on a white 100 % cotton tee to verify line sharpness and color fidelity.  
- The proof reveals that the metallic silver spot appears slightly dull on cotton; this is the honest limitation I must work around.

## 7. Iteration & Trade‑off

- The trade‑off I accept is **color vibrancy versus print cost**. By limiting the palette to five spot colors, I keep the per‑shirt expense under $4.50, but I sacrifice the ability to render subtle gradients that a full‑color CMYK process would allow.  
- To mitigate this, I employ halftone patterns in the vector file, which simulate depth without adding extra inks.

## 8. Final Checklist

- [ ] Vector artwork at 12 × 12 in, 300 dpi  
- [ ] 4‑5 spot colors with proper separations  
- [ ] Bleed included, no rasterized layers  
- [ ] Proof printed and approved  
- [ ] File saved as PDF/X‑1a and TIFF backup  

Through these steps I produce AI‑agent tee designs that are ready for immediate production, regardless of when the file is finally published.
