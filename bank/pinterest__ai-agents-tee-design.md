# AI agents tee design

# AI Agent‑Powered T‑Shirt Design

I approach each tee design as a repeatable workflow that blends prompt engineering with pixel‑perfect editing. The process stays the same whether the design is published tomorrow or months from now.

## Define the concept  
I start by writing a one‑sentence description of the visual idea, for example “a minimalist mountain silhouette with a rising sun”. I keep the concept broad enough to avoid copyrighted symbols while still giving the model a clear anchor.

## Gather reference material  
I collect three to five high‑resolution images that match the mood. I store them in a folder named after the concept and note the dominant colors and shapes. This step typically takes about 15 minutes.

## Craft the prompt  
I use a structured prompt format that includes style, composition, and technical details. A sample prompt looks like:

```
minimalist mountain silhouette, rising sun, flat vector style, limited to 4 colors, 12x12 inch canvas, 300 DPI, 4000x4000 pixels, clean lines, no text
```

I experiment with variations, adjusting the number of colors or the level of detail until the generated image feels right. This iteration phase usually consumes 30–45 minutes.

## Generate the image  
I run the prompt in a text‑to‑image model such as Stable Diffusion XL. I set the sampler to “Euler a”, the steps to 50, and enable the “high‑resolution fix” to preserve detail at the target size. The output is a 1024×1024 PNG that I then upscale to 4000×4000 using the model’s built‑in upscaler, which takes roughly 2 minutes per image.

## Refine in Photoshop  
I open the upscaled file in Adobe Photoshop. I check the edges for artifacts, adjust contrast, and ensure the color palette stays within the four‑color limit I specified. I also add a 0.125‑inch bleed around the edges for print safety. This refinement step generally requires 20–30 minutes.

## Export for print‑on‑demand  
I export the final artwork as a PNG with a transparent background, keeping the file size under 5 MB. I then upload it to a print‑on‑demand service, selecting a standard unisex tee and confirming the print area matches the 12×12‑inch canvas.

## Honest limitation  
One trade‑off I accept is that the AI may occasionally embed copyrighted elements — such as recognizable logos or trademarked characters — into the generated artwork. Detecting and manually removing these details adds extra time and sometimes forces me to restart the prompt generation, which can delay the overall timeline.

By following these concrete steps — concept definition, reference collection, structured prompting, model generation, pixel‑level refinement, and proper export — I create tee designs that remain viable for any future audience, without relying on fleeting trends or time‑bound references.
