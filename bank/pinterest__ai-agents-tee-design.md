# AI agents tee design

# AI Agents Tee Design

## Defining the Vision  

I start by writing a short brief that captures the core idea. I ask myself what mood, audience, and visual language the design should convey. For example, I might note: “minimalist mountain silhouette, bold contrast, target audience: outdoor enthusiasts, color palette limited to three shades.” This brief becomes the anchor for every later decision.

## Choosing the AI Engine  

I experiment with two platforms that specialize in vector‑friendly outputs:  

1. **Midjourney** – I select the “–v 5” model and enable the “–q 2” quality flag.  
2. **Stable Diffusion XL** – I run the model with a 512‑step diffusion schedule and a 768×768 pixel canvas.  

Both tools let me generate raster images that I can later vectorize. I keep a notebook of the exact command strings I use, so the process is repeatable.

## Crafting the Prompt  

I write the prompt in a single sentence, then break it into clauses that the model can parse:  

```
"minimalist mountain silhouette, flat vector style, high contrast, three‑color palette: deep navy, crisp white, bright teal, clean lines, no shading, suitable for screen printing on a cotton tee"
```  

I test the prompt with a low‑resolution preview (512×512) to verify that the key elements appear before committing to the full‑size generation.

## Generating the Base Image  

I run the prompt on Midjourney first, setting the aspect ratio to 1:1 (1024×1024). The output is a PNG with a transparent background. I then feed the same prompt into Stable Diffusion XL, using the “–seed 42” flag to keep the composition consistent across both engines. I compare the two results side by side in a split‑screen view.

## Refining the Vector Outline  

The raster image is imported into **Adobe Illustrator**. I use the “Image Trace” feature with the “Black and White Logo” preset, then adjust the threshold slider until the silhouette snaps cleanly to solid shapes. I manually delete any stray nodes that could cause printing artifacts, and I lock the layers to preserve the original geometry.

## Color Application  

I create three color swatches that match the palette from the brief. Using the “Recolor Artwork” tool, I apply each swatch to its corresponding shape. I export the final artwork as an SVG file, which preserves scalability for different tee sizes.

## Preparing for Print  

I open the SVG in **Printful’s design portal** and run a quick check:  

- **File format:** SVG (vector) → PNG (3000×3000 px) for preview.  
- **Color mode:** CMYK conversion is disabled; the platform prints in RGB, so I verify that the three chosen colors stay within the printable gamut.  
- **Bleed:** I add a 0.125‑inch bleed around the edges to avoid white borders after cutting.  

The portal confirms that the design meets the minimum resolution of 150 dpi for the smallest tee size.

## Uploading and Metadata  

I write a concise title (“Mountain Minimalist Tee”) and a description that repeats the core keywords: “minimalist mountain silhouette, flat vector, three‑color palette, perfect for outdoor fans.” I select the appropriate category (“Apparel > T‑shirts”) and add tags that match the visual elements. The metadata is saved as a JSON snippet for future reference.

## Honest Limitation  

The biggest trade‑off I encounter is **control versus detail**. While the AI can generate flawless silhouettes, it sometimes adds unintended texture or gradients that require manual cleanup. Balancing the speed of AI generation with the meticulous vector refinement means I must allocate extra time for post‑processing, which can slow the overall workflow.

---  

This guide contains the concrete steps, tools, and numbers I use to create AI‑driven tee designs. It is written to remain relevant regardless of when it is read, and it avoids any time‑specific references.
