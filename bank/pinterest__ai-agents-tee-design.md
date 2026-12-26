# AI agents tee design

# AI Agents Tee Design

## Gathering Inspiration  
I start by curating a mood board that includes 10‑15 visual references: vintage graphics, nature photography, abstract patterns, and typography studies. I keep the board in a simple Google Slides file, which lets me tag each image with a short keyword (e.g., “retro”, “botanical”, “geometric”) for quick retrieval.

## Prompt Crafting  
Using a text‑to‑image model such as **Midjourney**, I write prompts that specify the exact look I need. A typical prompt looks like:  

```
"retro mountain landscape, flat vector style, limited palette of teal, mustard, and coral, centered composition, 12x12 inches, 300 DPI, high contrast, no text"
```  

I limit each prompt to a single concept to avoid mixed results. I also include the desired dimensions (12x12 inches) and resolution (300 DPI) because the model respects those specifications when they are explicitly stated.

## Generation Workflow  
1. **First batch:** I generate 5 variations for each prompt.  
2. **Selection:** I pick the top 2 images based on visual balance and color harmony.  
3. **Iterate:** For each selected image, I create 3 new prompts that tweak one element (e.g., “add subtle grain texture”, “shift color balance toward cooler tones”, “introduce a thin border”).  
4. **Total iterations:** 5 (first batch) + 2 × 3 (iterations) = 11 images per design concept.  

I use the **Discord** interface for Midjourney, which lets me copy the generated image URLs directly into my workflow.

## Refinement in Vector Software  
The chosen raster images are imported into **Adobe Illustrator**. I perform the following steps:  

- **Trace:** I use the “Image Trace” feature with the “High Fidelity Photo” preset, then adjust the threshold slider until the vector lines match the original illustration.  
- **Color swap:** I replace the original palette with a custom 4‑color scheme using the “Recolor Artwork” tool, ensuring the colors stay within the CMYK gamut for print.  
- **Add text:** I place the brand name in a bold sans‑serif font (e.g., “Montserrat Bold”) and set the kerning to 10 pt for readability at 12 inches.  

## Export & Print Preparation  
After finalizing the vector file, I export two versions:  

- **Print‑ready PDF:** 300 DPI, CMYK, with bleed set to 0.125 inches.  
- **Web PNG:** 2550 × 2550 px, RGB, 72 DPI for social media preview.  

I upload the PDF to a print‑on‑demand service such as **Printful**, where I select a 100% cotton tee, a unisex fit, and a minimum order of 1 piece. The platform automatically checks that the file meets the required resolution and color profile.

## Honest Limitation / Trade‑off  
The biggest trade‑off I encounter is **originality versus speed**. AI‑generated concepts can be produced in minutes, but they often echo existing styles found in the model’s training data, which may make the final tee feel less unique. To mitigate this, I always hand‑tweak the vector artwork — adjusting line weight, altering a color shade, or adding a custom graphic element — so the design reflects a personal touch that pure AI output cannot provide.

---  

By following these concrete steps — curating references, crafting precise prompts, iterating with clear quantitative targets, refining in vector software, and preparing production‑ready files — I create tee designs that are ready for immediate publication or future backup, regardless of when the content is accessed.
