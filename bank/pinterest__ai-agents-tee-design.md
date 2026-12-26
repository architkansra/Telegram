# AI agents tee design

# AI Agents Tee Design

I create tee designs by pairing a clear visual concept with an AI agent that generates vector‑ready artwork. The process is repeatable and can be documented for future reference without relying on any temporal markers.

## Step 1 – Define the brief  
I start with a concise description of the theme, target audience, and color palette. For example, a “minimalist mountain silhouette in teal and charcoal” gives the AI a precise direction. I note the intended print size (typically 12 × 12 inches) and the required resolution (300 dpi, 3600 × 3600 pixels).

## Step 2 – Choose the AI tool  
I use Midjourney 5.2 for its stylized output and built‑in upscaling. The prompt format I employ is:  
`/imagine prompt: minimalist mountain silhouette, teal and charcoal, vector style, clean lines, high contrast --ar 1:1 --v 5.2`  

If I need a raster base for further editing, I switch to Stable Diffusion 2.1 with a 512 × 512 seed and a CFG scale of 7.

## Step 3 – Generate and iterate  
I run 10 variations for each prompt. Each generation takes roughly 30 seconds on a mid‑range GPU. I keep the three strongest candidates and note their aspect ratios and color balances. This iterative loop ensures I have options without manual sketching.

## Step 4 – Refine in vector software  
I import the selected PNGs into Adobe Illustrator. Using the “Image Trace” function, I convert the raster image to a vector path. I adjust anchor points to clean up any stray pixels, and I lock the color swatches to the exact hex values (e.g., #008080 for teal, #333333 for charcoal). The final file is saved as an SVG for scalability and as a PDF for print‑ready output.

## Step 5 – Test the design on a mockup  
I place the SVG onto a mockup template in Placeit, adjusting the size to fit a standard unisex tee. I verify that the design remains crisp at 100 % scale and that the color contrast meets the 4.5:1 accessibility ratio required for printed fabric.

## Honest limitation  
A trade‑off I accept is that AI‑generated illustrations may contain subtle copyright‑related elements that require manual verification. Even though the tools are powerful, I must spend additional time reviewing the output to ensure the final tee design is legally safe for commercial distribution.

By following these concrete steps—defining a brief, selecting a specific AI engine, iterating a set number of times, converting to vector, and testing on a mockup—I produce tee designs that remain viable regardless of when the content is accessed. The workflow balances automation with human oversight, delivering a reliable product while acknowledging the necessary manual checks.
