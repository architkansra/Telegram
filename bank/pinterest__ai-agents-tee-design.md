# AI agents tee design

# AI Agent T‑Shirt Design: A Practical Guide

I design AI‑generated tee graphics for an automated online‑earning system, and I follow a repeatable workflow that balances speed and quality.

## 1. Define the visual concept  
I start with a short, concrete description of the motif. For example: “a stylized robot holding a coffee cup, flat‑design illustration, centered composition, no background.”

## 2. Write the prompt for the image generator  
I craft a prompt that includes style, detail level, and technical constraints. A typical prompt looks like this:  

```
minimalist vector illustration of a robot sipping coffee, flat design, two‑tone color palette, high contrast, centered, no background, 3000×3000 pixels, 300 DPI
```  

I add platform‑specific parameters when using Midjourney: `--ar 1:1 --v 5 --q 2`. When using Stable Diffusion, I set the sampler to Euler a, steps to 30, and CFG scale to 7.

## 3. Generate the image  
I run the prompt in the chosen tool, review the four variations, and select the one that best matches the concept. The generator typically produces a 1024×1024 base, which I upscale to the target 3000×3000 size using the tool’s built‑in upscaler.

## 4. Refine in Photoshop  
I open the upscaled PNG in Photoshop. I perform the following edits:  

- Remove any stray pixels or artifacts with the eraser tool.  
- Adjust contrast and brightness using Levels (input levels 0, 1.0, 255).  
- Ensure the file has a transparent background (Layer → Delete → Transparent).  

## 5. Resize to print specifications  
The print‑on‑demand service requires a minimum of 300 DPI for a 12×12‑inch design. I confirm the dimensions are 3000×3000 pixels, which meets the 300 DPI requirement. I export the final file as PNG with the sRGB color profile.

## 6. Upload and configure the product  
I upload the PNG to the e‑commerce backend, select “t‑shirt” as the product type, and fill in the title and description using the same keyword focus as the visual. The system automatically generates the mockup using the transparent PNG.

## 7. Monitor performance  
I track conversion metrics (click‑through rate, sales) to see which designs resonate with the audience. The data guides future prompt tweaks.

## Honest limitation / trade‑off  
The main trade‑off is between generation speed and visual fidelity. Faster, lower‑quality outputs save time but often require more manual cleanup, reducing overall efficiency. I balance this by setting a modest CFG scale and using the upscaler only when the base image is already close to the desired look. This approach keeps the turnaround quick while maintaining a clean, print‑ready file.
