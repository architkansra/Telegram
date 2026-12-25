# AI agents tee design

# Designing AI Agent T‑Shirt Graphics with Automated Workflows  

I begin every tee design by defining the core visual concept of the AI agent. The goal is to translate a recognizable silhouette — often a stylized robot head, circuit pattern, or data stream — into a shape that reads clearly at small sizes.  

**Step 1 – Canvas and Resolution**  
I set up a 2000 × 2000 pixel canvas in Adobe Photoshop and lock the resolution at 300 DPI. This size provides enough pixel density for both digital preview and high‑quality print output.  

**Step 2 – Prompt Generation**  
Using Midjourney, I craft a prompt that emphasizes clean lines and limited detail:  
```
/imagine prompt: minimalist AI agent icon, single‑color outline, flat design, high contrast, suitable for textile printing --v 5 --ar 1:1
```  
The output typically yields a vector‑style image that I can import directly into Illustrator.  

**Step 3 – Vector Refinement**  
In Adobe Illustrator, I trace the raster image with the Image Trace feature, set to “Black and White Logo” mode, and adjust the threshold until the edges are crisp. I then simplify the paths, reducing node count to keep the file lightweight for print‑on‑demand services.  

**Step 4 – Color Palette Management**  
I limit the palette to six colors maximum, using Pantone‑matched swatches to ensure color consistency across different print providers. For example, I choose:  
- Pantone 286 C (primary blue)  
- Pantone 123 C (accent orange)  
- Pantone 7479 C (secondary teal)  
- Pantone Black 6 C (outline)  
- Pantone Cool Gray 11 C (background)  
- Pantone White (negative space)  

This constraint helps maintain sharpness on fabric while keeping production costs low.  

**Step 5 – Mockup Testing**  
I place the vector on three mockup templates — white, heather gray, and black shirts — using Placeit’s mockup generator. I evaluate readability at 2 inches, 3 inches, and 4 inches printed size. The design retains clarity down to 2 inches on the black shirt, but the white shirt shows a slight loss of contrast when the background is also white.  

**Step 6 – File Export**  
For print‑on‑demand integration, I export two files:  
- PNG with transparent background at 300 DPI (for digital previews)  
- PDF with CMYK color profile at 300 DPI (for production)  

I name the files following a consistent convention: `AI_Agent_Tee_Design_v1.png` and `AI_Agent_Tee_Design_v1.pdf`.  

**Honest Limitation**  
The primary trade‑off is the reduction of fine detail. By restricting the number of colors and simplifying line work, the design stays legible on small prints, but intricate textures — such as micro‑circuit patterns — become less distinct. This means I must balance visual interest with the practical need for clear, high‑contrast graphics.  

Through these concrete steps — precise canvas settings, targeted prompts, vector tracing, strict color limits, and systematic mockup testing — I create AI agent tee designs that remain effective and market‑ready regardless of when the content is accessed.
