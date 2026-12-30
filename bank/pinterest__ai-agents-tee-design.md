# AI agents tee design

## Designing AI Agent Tee Prints: A Step‑by‑Step Guide

I begin with a clear concept sketch on paper, noting the core theme, color palette, and any brand guidelines. The sketch is scanned at 600 dpi and saved as a PNG for reference.

**Prompt creation**  
I write a detailed prompt for the AI agent, specifying the subject, style, and composition. Example: “A minimalist line‑art illustration of a stylized robot holding a coffee cup, flat colors, limited to three shades of teal and gray, centered composition, 1024 × 1024 pixels.” I keep the prompt under 30 words to maintain focus.

**Generation**  
I run the prompt through Stable Diffusion XL on a local workstation equipped with an RTX 4090. I set the sampler to Euler a, steps to 50, and CFG scale to 7. I generate five variations, each saved as a separate PNG file.

**Upscaling**  
For print‑ready quality, I upscale the chosen variation using Topaz Gigapixel AI to 3000 × 3000 pixels, preserving sharp edges. The upscaled file is saved as a TIFF with LZW compression.

**Color refinement**  
I open the TIFF in Adobe Photoshop. I adjust the color balance to match the brand’s exact Pantone values, using the color picker to set HEX codes such as #006D77 and #A7C4BC. I also add a 0.5 mm bleed around the edges.

**Mockup creation**  
I import the final design into Placeit, selecting a unisex tee mockup. I position the artwork centrally, scaling it to occupy 45 % of the shirt’s front area. I export the mockup as a high‑resolution JPEG (300 dpi) for portfolio use.

**Export for production**  
The production‑ready file is exported as a PNG with a transparent background, 300 dpi, and a maximum file size of 5 MB. I verify that the color mode is RGB for digital printing.

**Upload and testing**  
I upload the PNG to the print‑on‑demand platform’s design tool, run a quick preview, and confirm that the print area aligns with the template’s safe zone. I note a trade‑off: the AI‑generated line work sometimes produces thin strokes that may disappear after sublimation, requiring a slight thickening in the final edit.

**One honest limitation**  
The main limitation is the need for manual refinement; AI can generate stylized art quickly, but achieving perfect brand consistency often demands additional tweaking in Photoshop or Illustrator.

By following these concrete steps — concept sketch, precise prompt, high‑quality generation, upscaling, color matching, mockup placement, and final export — I create AI‑driven tee designs that remain relevant and printable whenever the content is accessed.
