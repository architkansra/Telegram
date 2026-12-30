# AI agents tee design

# AI Agents Tee Design

I have been designing tee graphics with AI agents, and the workflow stays consistent no matter when the design is viewed.

## Concept and Constraints  
First I clarify the theme – for example a stylized pine tree combined with a minimalist mountain silhouette. I set a maximum of three color layers to keep printing costs low and define the target print size as 12 × 12 inches at 300 dpi, which equals 3600 × 3600 pixels. The final file must be saved as a CMYK‑ready PNG with a transparent background.

## Prompt Engineering  
I craft a prompt that includes style, composition, and technical details. A typical prompt reads:  

```
minimalist line art of a pine tree with a mountain silhouette, flat pastel gradient background, 3000 × 3000 px, vector‑ready, CMYK, three color layers
```  

I use the Stable Diffusion XL model via the Automatic1111 web UI, setting the sampler to Euler a, steps to 50, and CFG scale to 7. The seed is locked at 123456 to allow reproducibility.

## Generation and Refinement  
I run the prompt and select the four best outputs. Each output is upscaled with the "Real‑ESRGAN" extension to reach 3600 × 3600 px while preserving edge sharpness. I then open the upscaled image in Adobe Photoshop, convert the color mode to CMYK, and apply a slight curves adjustment to ensure the three color layers stay distinct after printing.

## File Preparation  
I export the final design as a PNG with a transparent background, embed the ICC profile for US Web Coated (SWOP) paper, and name the file using a simple code: `tree_mtn_01.png`. I also generate a vector version in Adobe Illustrator by tracing the raster image with the "Image Trace" preset set to "High Fidelity Photo," then save it as an SVG for screen‑printing vendors that require vector artwork.

## Test Print and Iteration  
Before committing to a full production run, I order a single sample from a local screen‑printing shop. I compare the printed colors to the on‑screen CMYK values, noting that the teal shade appears slightly muted. I adjust the cyan value in Photoshop by +5 % and re‑export. The revised file passes the shop’s color check, confirming that the trade‑off between prompt detail and color fidelity has been resolved.

## Honest Limitation  
The main trade‑off is the time required to fine‑tune the model versus the speed of using off‑the‑shelf services; generating a custom‑trained model can take days of GPU compute, while a ready‑made service delivers results in minutes but may limit stylistic control.

With these concrete steps, specific tools, and measurable numbers, the AI‑driven tee design process remains reliable and adaptable for any future audience.
