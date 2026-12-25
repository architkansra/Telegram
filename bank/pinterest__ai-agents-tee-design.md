# AI agents tee design

# AI Agent‑Powered Tee Design

I begin each tee design by sketching a quick concept list on paper: a central graphic, a short slogan, and a limited color palette of three to four hues. The goal is to keep the visual language simple enough for clear reproduction on fabric.

To generate the graphic, I rely on a generative AI agent such as Midjourney or a locally run Stable Diffusion instance with a custom LoRA trained on vector‑style illustrations. I craft a prompt that includes precise visual constraints:

- “minimalist line drawing of a coffee cup, flat design, 2‑color palette, white background, 500×500 px, high contrast, clean edges”

I set the aspect ratio to 1:1, use a stylize value of 250, and request four variations. The AI returns four 500×500 px images; I select the one with the strongest silhouette and the most balanced negative space.

Next, I upscale the chosen image to 2000×2000 px using the built‑in upscaler. This step preserves detail when the design is printed at larger sizes. I then import the upscaled file into Photoshop, convert the color mode to CMYK, and verify that the resolution meets 300 DPI for print quality.

After confirming the color balance, I export two files: a PNG with a transparent background for digital mockups, and a PDF with bleed marks for the print‑on‑demand service. I upload the PDF to the platform, position the design on a standard unisex tee template, and generate a preview to check alignment and scale.

**Concrete workflow numbers**  
- Concept list: 5 minutes  
- Prompt writing and generation: 15 minutes  
- Upscaling and Photoshop adjustments: 20 minutes  
- Export and upload: 10 minutes  

The entire process typically takes about 2 hours from idea to final file, allowing me to produce multiple designs in a single work session.

**Limitation and trade‑off**  
The main trade‑off is the need for iterative prompt refinement; vague descriptors lead to inconsistent results, requiring several generations before a satisfactory image emerges. This adds time to the workflow but ensures the final tee design aligns with the intended visual style.
