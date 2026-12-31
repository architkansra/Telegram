# AI agents tee design

## AI Agents for T-Shirt Design

I start by selecting an AI image generator that supports vector output, such as Midjourney or Stable Diffusion with a vectorizer plugin. I set the canvas size to 3000 × 3000 px at 300 dpi, which gives a crisp 10 × 10 inch print at 300 dpi. I write a prompt that specifies the theme, color palette, and style; for example: "minimalist mountain silhouette, teal and charcoal, flat vector style, clean lines". I run the generator three times, each with a different seed, to get a variety of options.

Next, I import the best raster result into Adobe Illustrator. I use the Image Trace feature, set the threshold to 0.45, and choose the "High Fidelity Photo" preset. This converts the raster image into editable vectors. I then simplify the paths, reducing node count by about 30 % while preserving the silhouette shape. The final vector file is saved as an SVG.

For the layout, I open a blank 12 × 12 inch artboard in Canva. I place the vector in the center, add a bold sans‑serif headline above it, and choose a two‑color palette that matches the vector. I export the design as a PNG with a transparent background at 300 dpi, ready for print‑on‑demand services.

I usually spend about two hours on a single design, from prompt to export. The workflow is repeatable, and I can produce a new design every day without redesigning from scratch.

**Limitation** – The biggest trade‑off is the need for precise prompt wording; a vague prompt can produce a design that requires extensive manual cleanup, which adds time and may affect the final quality.
