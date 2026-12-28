# AI agents tee design

# AI Agents Tee Design  

I create tee designs by pairing a generative AI agent with my own visual refinement process. The workflow is built around three core stages: prompt engineering, iterative rendering, and production preparation. Each stage includes concrete tools, measurable parameters, and a clear step‑by‑step routine that can be reproduced months from now without relying on any fleeting trends.  

## Prompt Engineering  

1. **Define the visual concept** – I start with a single noun phrase that captures the core idea, such as “retro mountain sunrise” or “minimalist geometric fox.”  
2. **Select a style reference** – I choose a style anchor from a curated list of artists or design movements, for example “mid‑century modern illustration” or “low‑poly vector art.”  
3. **Set quantitative parameters** – I specify dimensions, color count, and detail level. Typical values are:  
   - Canvas size: 3000 × 3000 px (ensures high‑resolution output)  
   - Color palette: 8‑color limit (to keep printing costs low)  
   - Detail level: “high” for intricate subjects, “medium” for simpler forms  
4. **Craft the prompt** – I combine the noun, style, and parameters into a concise prompt. Example:  

   ```
   retro mountain sunrise, mid‑century modern illustration, 8‑color palette, high detail, 3000×3000 px
   ```  

   I keep the prompt under 25 words to avoid ambiguity.  

5. **Choose the AI agent** – I use Stable Diffusion XL (SDXL) via the Automatic1111 web UI because it offers fine‑grained control over sampling steps and CFG scale.  

## Iterative Rendering  

1. **Generate the base image** – I run the prompt with 50 sampling steps and a CFG scale of 7.5. The initial output often contains minor compositional flaws.  
2. **Analyze and edit** – I import the PNG into Affinity Photo. Using the “Crop” tool, I trim excess whitespace to a 4:5 ratio, which matches standard tee printable area.  
3. **Refine details** – I apply a layer mask to isolate the main subject and use the “Clone Stamp” at 30 % opacity to correct texture inconsistencies.  
4. **Color harmony check** – I run the image through Adobe Color Thrive to verify that the 8‑color palette stays within the CMYK gamut required by most print‑on‑demand services.  
5. **Export** – I save a lossless PNG at 300 dpi and a separate transparent PNG for the final upload.  

## Production Preparation  

1. **Select a print‑on‑demand platform** – I use Printful because it supports direct PNG uploads and provides real‑time mockup previews.  
2. **Upload the transparent PNG** – I choose the “All‑Over Print” option for a full‑bleed design, or the “Centered Print” option for a chest‑size graphic.  
3. **Set product parameters** – I pick a unisex cotton tee (weight 180 gsm) and configure the print size to 10 × 12 inches, which aligns with the 4:5 crop I performed earlier.  
4. **Preview and order a sample** – I generate a mockup, inspect the placement, and order a single sample to verify color fidelity.  

## Honest Limitation  

The trade‑off I accept is that AI‑generated artwork can sometimes lack the subtle hand‑crafted imperfections that give a design a distinct, authentic feel. While the algorithm excels at rapid iteration, it may produce overly perfect gradients or repetitive patterns that feel generic. To mitigate this, I always perform at least two manual editing passes and verify the final print against the on‑screen mockup.  

By adhering to this structured, tool‑specific process — prompt engineering with quantified parameters, disciplined iteration using professional editing software, and precise production setup — I create tee designs that remain viable and appealing regardless of when the content is accessed.
