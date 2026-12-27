# AI agents tee design

## AI Agent‑Powered Tee Design for Pinterest Pins  

I begin every tee design by writing a concise brief that specifies the product niche, target demographic, and a three‑color palette (e.g., navy, teal, and ivory). The brief also notes the intended use: a 3000 × 3000 px PNG with a transparent background, under 2 MB file size, and a minimum contrast ratio of 4.5:1 for accessibility.  

**Tool selection**  
- **Midjourney v5** for rapid concept generation. I set the aspect ratio to 1:1, choose a seed (e.g., 12345) for reproducibility, and request five variations per prompt.  
- **Stable Diffusion 2.1** for style transfer; I apply a “line‑art” LoRA and run 30 inference steps to keep rendering time under two minutes per image.  
- **Adobe Photoshop** for final polishing; I use layer masks, vector shape tools, and the “Export As” function to produce the final PNG.  

**Step‑by‑step workflow**  

1. **Prompt creation** – I craft a prompt that includes the product type, style keyword (flat, minimalist, line art), and color count. Example: “flat line art of a coffee mug, two‑tone palette, navy and ivory, centered composition”.  
2. **Generation** – In Midjourney I submit the prompt, wait for the four‑image grid, then upscale the best candidate. I repeat the upscale once to reach the 3000 × 3000 px resolution.  
3. **Style refinement** – I import the upscaled image into Stable Diffusion, apply the line‑art LoRA, and generate a clean vector‑ready version. I save the output as a PSD file with separate layers for background, foreground, and text.  
4. **Manual tweaking** – In Photoshop I adjust line weight, align elements to a 5 mm grid, and add optional tagline text using a brand‑approved font (size 48 pt). I verify the file size stays below 2 MB by compressing PNG without losing quality.  
5. **Accessibility check** – I run the design through a contrast checker; if the ratio falls below 4.5:1, I tweak the teal shade until the threshold is met.  
6. **Automation** – A three‑step Zapier workflow watches a Google Sheet for new product rows, triggers the Midjourney prompt, and saves the final PNG to a designated Dropbox folder, completing the cycle in under five minutes per design.  

**Concrete metrics I track**  

- **Resolution:** 3000 × 3000 px, 300 DPI  
- **File size:** ≤ 2 MB (PNG, transparent)  
- **Color palette:** exactly three brand colors, each with HEX values stored in a JSON file for consistency  
- **Iterations:** 5 prompt variations, 2 upscales, 1 style‑transfer run  
- **Time per design:** 12‑18 minutes total (including automation overhead)  

**Honest limitation**  
The AI often produces designs that lack the subtle hand‑drawn imperfections that convey brand personality, so I must spend 15‑30 minutes manually refining line work or adding texture. This trade‑off between speed and brand authenticity means I cannot rely solely on the AI output for premium‑tier tee lines.  

By following these concrete steps and monitoring the listed metrics, I create Pinterest‑ready tee designs that remain effective long after the initial launch, without depending on any time‑bound trends or news.
