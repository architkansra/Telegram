# AI agents tee design

# AI‑Powered Tee Design: A Practical Guide

I begin each tee design by gathering visual references. I create a mood board in Milanote, pulling in vintage graphics, nature photography, and abstract patterns. The board usually contains 15–20 images, which helps me articulate the style direction before I fire up any generative model.

**Prompt engineering** is the first concrete step. I write prompts that specify composition, color palette, and mood. For example:  
- “A minimalist mountain silhouette in teal and charcoal, flat vector style, centered on a white background.”  
I keep the prompt length around 25 words to stay within the model’s token limit and avoid vague adjectives. I experiment with 3–5 variations of the same concept, adjusting the style keyword (e.g., “line art”, “watercolor”, “pixel art”) to see how the output shifts.

The generative engine I use is Stable Diffusion XL, run locally on a GPU with 12 GB VRAM. I set the resolution to 1024 × 1024 pixels and the inference steps to 30. After the initial render, I upscale the image with Topaz Gigapixel AI to 2048 × 2048 pixels, preserving edge detail for screen‑printing.

**Post‑processing** happens in Adobe Photoshop. I convert the PNG to CMYK, check the color gamut, and add a 0.5 mm bleed around the edges. I also create a vector version in Illustrator for clients who request embroidered logos; this step typically takes 20–30 minutes per design.

Once the artwork is finalized, I upload it to a print‑on‑demand platform (Printful). The platform charges $4.50 per shirt for DTG printing, and I set my retail price at $19.99, yielding a $15.49 margin per unit. I schedule the product listing to go live immediately, but I keep the design file in a private cloud folder for future revisions.

**One honest limitation** I’ve encountered is color fidelity. The AI may produce gradients that look vibrant on screen but shift noticeably when printed on dark garments, especially with neon shades. To mitigate this, I always request a physical proof before committing to a bulk order, which adds about 2–3 days to the production timeline and an extra $2 per sample.

Overall, the workflow is repeatable: mood board → prompt → generate → upscale → post‑process → upload → sell. By sticking to these concrete steps and acknowledging the trade‑off of color adjustment, I can consistently produce market‑ready tee designs without relying on fleeting trends or time‑bound references.
