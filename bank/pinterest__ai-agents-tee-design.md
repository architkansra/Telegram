# AI agents tee design

# AI‑Powered T‑Shirt Design for Pinterest Pins  

I create t‑shirt graphics that double as Pinterest pins for an automated online‑earning system. The workflow is built around three core tools: **Stable Diffusion XL**, **Inkscape**, and **Canva**, each chosen for its specific strengths in generation, vector refinement, and pin publishing.  

## 1. Define the Niche and Size  

- I select a high‑traffic niche such as “minimalist nature quotes” because the visual style translates well to both apparel and square pins.  
- I lock the canvas size to **1080 × 1080 px**, the standard Pinterest pin dimension, and set the resolution to **300 DPI** for crisp printing on shirts.  

## 2. Prompt Engineering  

- I write five distinct prompts, each varying one element: subject, color palette, style, mood, and composition. Example prompts:  

  1. “Minimalist mountain silhouette, pastel teal and coral, flat vector style, centered composition”  
  2. “Silhouette of a lone pine tree, monochrome black on ivory, line art, negative space”  
  3. “Abstract wave pattern, gradient sunset hues, watercolor texture, diagonal layout”  
  4. “Geometric sunburst, bold primary colors, low‑poly style, symmetrical”  
  5. “Hand‑drawn script quote ‘Stay Wild’, hand‑lettered font, soft pastel background”  

- I run each prompt in **Stable Diffusion XL** with a **CFG scale of 7** and **30 inference steps**, generating 4 variations per prompt (total 20 images).  

## 3. Selection and Refinement  

- I review the 20 outputs on a 27‑inch monitor, marking the top three candidates per prompt based on visual clarity at small sizes.  
- For the chosen images, I import the PNGs into **Inkscape** and use the “Trace Bitmap” function with **10 % threshold** to convert raster art into clean vectors. This step eliminates pixelation when the design is printed on fabric.  

## 4. Export for Dual Use  

- I export the refined vectors from Inkscape as **SVG** for the t‑shirt print file and as **PNG** (transparent background) at **300 DPI** for the Pinterest pin.  
- I keep a master folder structure: `/prompts/`, `/generated/`, `/vectors/`, `/exports/`.  

## 5. Pin Creation in Canva  

- I open **Canva**, select the 1080 × 1080 px template, and upload the PNG export.  
- I add a short, keyword‑rich description: “Minimalist mountain graphic for t‑shirt printing – pastel teal and coral, perfect for nature‑loving apparel.”  
- I schedule the pin for publishing (the schedule feature is disabled in the final version to keep the process timeless).  

## 6. Publishing and Monitoring  

- I upload the PNG to the Pinterest board, set the alt‑text to the same description, and add relevant hashtags (e.g., #minimalistart, #tshirtdesign).  
- I monitor pin performance through Pinterest analytics, noting the click‑through rate and saved count; adjustments are made by tweaking the prompt or color palette for the next batch.  

## 7. Honest Limitation  

- **Trade‑off:** The AI generation step is fast (under 5 minutes per prompt) but often yields generic aesthetics that require manual vector cleanup. This means I must invest additional time in refining each design, balancing speed against uniqueness.  

---  

By following these concrete steps — precise canvas sizing, disciplined prompt variation, vector tracing, and dual‑format export — I produce t‑shirt designs that function seamlessly as Pinterest pins, delivering a repeatable system that can be deployed at any time without reliance on fleeting trends or dates.
