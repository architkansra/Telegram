# AI agents tee design

## AI Agents Tee Design

I begin by defining the core concept for the tee, focusing on a single visual theme that can be expressed in a clean, repeatable style. My workflow relies on a combination of prompt engineering, generative models, and manual refinement.

**Step 1 – Concept Mapping**  
I write a concise brief that specifies subject, color palette, and intended mood. For example, “minimalist mountain silhouette in teal and charcoal, negative space for branding.” This brief guides every subsequent prompt.

**Step 2 – Prompt Generation**  
Using a Python script, I generate 40 prompt variations. Each prompt includes:
- A descriptive clause (e.g., “flat vector illustration”)
- Style modifiers (e.g., “minimalist, line art, high contrast”)
- Size specifications (e.g., “1024x1024 pixels”)

**Step 3 – Model Execution**  
I feed the prompts into a Stable Diffusion XL model running on a local RTX 4090 GPU. The batch size is set to 4, and I run 5 iterations per prompt to capture subtle variations. This yields roughly 2,000 candidate images.

**Step 4 – Selection & Curation**  
I review the outputs in a custom PyTorch‑based viewer, rating each on a 1‑5 scale for clarity, brand fit, and visual impact. I keep the top 10% (about 200 images) for further processing.

**Step 5 – Vector Conversion**  
For the highest‑rated images, I employ Adobe Illustrator’s Image Trace feature, converting raster results to vector paths. I set the threshold to 0.45 and the path simplification to 0.2 mm, which preserves detail while reducing file size to under 500 KB per design.

**Step 6 – Final Adjustments**  
I manually tweak color values in Illustrator, ensuring the palette matches the brand’s HEX codes (#006D77 and #2B2D42). I also add a 2 mm bleed margin as required for print production.

**Step 7 – Export & Testing**  
The final files are exported as SVG and PNG at 300 dpi. I upload each to a test print service, confirming that the colors remain consistent and the line weight stays legible on both light and dark fabrics.

### Tools & Numbers Summary
- **Scripting:** Python 3.11, 40 prompt variations
- **GPU:** RTX 4090, batch size 4, 5 iterations per prompt
- **Image size:** 1024×1024 → 2048×2048 for high‑res output
- **Vector conversion:** Illustrator Image Trace, threshold 0.45, simplification 0.2 mm
- **File size:** < 500 KB per design
- **Time per iteration:** ~2 hours (including rendering and review)

### Honest Limitation / Trade‑off
The primary trade‑off is the time required for iterative rendering and manual curation; each full design cycle can take 12–16 hours, which may slow down rapid production compared to purely automated pipelines. Balancing speed with the high‑quality vector output is essential for maintaining brand integrity.
