# AI agents tee design

## AI Agent‑Powered T‑Shirt Design Workflow

I begin by selecting an AI image generator that offers high‑resolution output. In my experience, **Midjourney** and **Stable Diffusion** provide the most consistent results for fabric‑ready graphics.

1. **Prompt creation**  
   I write a concise prompt that specifies the theme, color palette, and style. For example: “minimalist mountain silhouette, teal and charcoal, vector style, 3000 × 3000 px”. I spend roughly 15 minutes refining the wording to guide the model toward the exact look I need.

2. **Generation and selection**  
   I run the prompt four times, capturing the four distinct variations the model produces. I then choose the strongest composition, which typically takes about 5 minutes per iteration. The selected image is saved as a PNG with a transparent background.

3. **Upscaling and cleanup**  
   Using **Topaz Gigapixel AI**, I upscale the chosen PNG to 6000 × 6000 px to ensure crisp printing on larger shirts. This step adds about 10 minutes per design. I then open the file in **Adobe Photoshop**, remove any unwanted artifacts, and adjust contrast to match the printable color profile (CMYK → RGB conversion).

4. **Mockup creation**  
   I import the final artwork into **Canva**, applying it to a t‑shirt mockup template. I adjust placement and size, ensuring the design sits correctly within the printable area (typically 10 × 12 inches). This mockup step takes roughly 8 minutes.

5. **Export and upload**  
   I export the mockup as a high‑quality JPEG (300 dpi) and upload it to a print‑on‑demand platform such as **Printful**. The platform automatically generates the product file, and I set the price and launch the listing. The upload and configuration process consumes about 5 minutes.

**Concrete numbers at a glance**  
- Prompt refinement: 15 minutes  
- Generation (4 variations): 20 minutes total  
- Upscaling and Photoshop cleanup: 10 minutes  
- Mockup assembly in Canva: 8 minutes  
- Upload to Printful: 5 minutes  

**Overall time investment:** Approximately 58 minutes per t‑shirt design, allowing me to produce 2–3 designs per hour when working continuously.

**Honest limitation / trade‑off**  
The primary trade‑off is that AI‑generated artwork often requires manual cleanup. Roughly 10‑15 % of the total design time is spent correcting AI‑produced imperfections, such as stray lines or color mismatches, which cannot be eliminated entirely without sacrificing the speed advantage of the AI agent. This extra manual effort is the most noticeable limitation of the workflow.
