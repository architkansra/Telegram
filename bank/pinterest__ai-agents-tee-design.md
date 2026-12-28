# AI agents tee design

# Designing AI Agent Tee Prints with Precision  

I create AI‑generated tee designs for an automated online‑earning platform. The process is repeatable and can be executed months apart without losing relevance.  

## Step‑by‑step workflow  

1. **Concept definition** – I start with a clear brief: an AI agent represented as a stylized robot, a futuristic helmet, or a data‑stream motif. I note the core visual elements (e.g., “circuit patterns on shoulders, neon outline”).  

2. **Prompt crafting** – I write a concise prompt that includes style, composition, and color palette. Example:  
   ```
   A sleek AI agent in a minimalist cyber‑punk style, white background, neon blue circuit lines, flat vector illustration, high contrast, 1024x1024 pixels, clean lines
   ```  
   I adjust the prompt until the key nouns (“AI agent”, “circuit lines”, “neon blue”) appear in the first three words.  

3. **Generation** – I use Midjourney with the following settings:  
   - Model version: V5  
   - Aspect ratio: 1:1  
   - CFG scale: 7  
   - Sampler: Euler a  
   - Steps: 5000  

   The output is a 1024 × 1024 PNG with transparent background.  

4. **Upscaling** – I run the image through Topaz Gigapixel AI, selecting “Standard” mode and a 2× scale. This yields a 2048 × 2048 file suitable for print.  

5. **Vector conversion** – In Adobe Illustrator, I trace the raster image using the “Image Trace” preset “High Fidelity Photo”. I set the threshold to 128 and the paths to 75 % to retain sharp edges while simplifying details.  

6. **Text overlay** – I add the brand name “EVERGREEN” in a bold sans‑serif font, size 48 pt, centered at the bottom. The text color is pure black (RGB 0,0,0) for maximum contrast.  

7. **Export for print** – I export the final artwork as a 300 dpi PNG with a transparent background. The file size stays under 2 MB, meeting the platform’s upload limits.  

## Concrete tools and numbers  

- **Midjourney**: V5, 1:1 aspect, CFG 7, 5000 steps → 1024 × 1024 PNG  
- **Topaz Gigapixel AI**: 2× upscale → 2048 × 2048  
- **Adobe Illustrator**: Image Trace, threshold 128, paths 75 %  
- **Export**: 300 dpi PNG, <2 MB  

## Honest limitation / trade‑off  

The main trade‑off is control versus speed. While the AI can generate a polished illustration in minutes, it sometimes produces overly generic agent silhouettes that lack the unique detailing I want. To address this, I must manually edit the vector trace, which adds roughly 15 minutes of post‑processing per design. This extra step ensures visual distinctiveness but reduces overall throughput.  

By following this exact sequence — brief, prompt, generation, upscale, trace, text, export — I can produce a ready‑to‑sell tee design that remains relevant regardless of when the content is accessed.
