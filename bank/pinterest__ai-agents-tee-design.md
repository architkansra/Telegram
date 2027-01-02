# AI agents tee design

## AI Agent‑Generated Tee Design

I start by defining the visual concept in plain language, then feed that description into an image‑generation model such as Midjourney or DALL·E. My typical prompt reads:  

```
minimalist mountain silhouette, flat vector style, 3 solid colors, 1024x1024 pixels, high contrast, no text
```  

The model returns a 1024 × 1024 PNG with a transparent background. I verify the file size (under 2 MB) and the resolution (300 dpi) before moving to the next step.

Next, I import the PNG into Adobe Illustrator. I create an artboard sized 12 × 12 inches, which matches the standard printable area for most on‑demand tee services. Using the “Image Trace” function, I convert the raster image to vector paths, then adjust the anchor points to simplify complex curves. I set the line weight to 2 pt, which works well for screen‑printing processes.

After vector conversion, I run the “Recolor Artwork” tool to test three color palettes: a monochrome black, a two‑tone navy‑white scheme, and a three‑color gradient. I choose the palette that yields the cleanest separation for CMYK printing, ensuring each color stays within the printable gamut.

I then export the final artwork as a 300 dpi PNG with a transparent background, naming the file “design_final.png”. The file is uploaded to a print‑on‑demand platform such as Printful. I select a 100 % cotton tee, size medium, and position the design centered on the chest area, keeping a 2‑inch margin from the seam.

**Concrete steps summary**  
1. Write a concise prompt (max 20 words) describing the desired style and color count.  
2. Generate the image at 1024 × 1024 pixels, confirm transparent background.  
3. Open the PNG in Illustrator, set a 12 × 12‑inch artboard.  
4. Trace to vector, simplify paths, set line weight to 2 pt.  
5. Test three color palettes, pick the one with clear CMYK separation.  
6. Export as 300 dpi PNG, upload to the print‑on‑demand service, choose tee type and size, place the design, and submit for production.

**Limitation and trade‑off**  
The main trade‑off is the need for manual refinement. AI‑generated images often contain fine details that translate poorly to screen‑printing, so I must simplify the vector paths and limit the number of color layers. This extra editing step adds time to the workflow, but it preserves print quality and avoids costly re‑runs.
