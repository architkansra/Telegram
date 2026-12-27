# AI agents tee design

# How I Use AI Agents to Design T-Shirts for Pinterest

I used to spend an entire afternoon sketching one tee concept, only to watch it get buried under newer pins on Pinterest. The problem wasn't my drawing speed. It was that I was making every design decision by hand—color palette, layout, mockup angle, keyword research—while I could only produce one asset at a time.

I built an agent-based workflow to handle the repetitive decisions so I can focus on curation. Here is the exact system I use, with the tools and numbers I track.

## What I mean by AI agents for tee design

I do not rely on a single prompt that spits out a finished shirt. I use a chain of specialized tools where one output feeds the next. One agent handles niche research, another generates graphic variations, a third cleans up backgrounds, and a fourth assembles the Pinterest pin. I act as the editor who approves or rejects at each gate.

## Step 1: Validate the niche before drawing anything

I start on Pinterest, not in a design app. I search for broad terms like "vintage tee graphic" or "minimalist streetwear shirt" and save 15 to 20 pins that perform well. I note:

- Dominant colors (usually no more than three per design)
- Line weight (thick, medium, or fine)
- Subject placement (centered chest print versus full sleeve wrap)
- Text style (serif, sans-serif, or hand-lettered)

I only move forward when I see a recurring visual pattern across at least five saved pins. If the search results are too scattered, I abandon the niche.

## Step 2: Generate concepts with an image agent

I use Midjourney for the initial graphic generation because it handles stylistic consistency well. My base prompt structure looks like this:

`[subject], [art style], [color palette], white background, flat vector style, t-shirt graphic design, no text, --ar 1:1 --stylize 250`

For one tee concept, I generate 40 to 60 variations. I do not look for a finished design. I look for one strong silhouette or composition that I can refine. I save the best three to five outputs and discard the rest.

If I need clean typography integrated into the graphic, I switch to Ideogram or Recraft, which render readable text more reliably than Midjourney.

## Step 3: Clean and vectorize the artwork

AI image generators produce raster files, which are risky for apparel printing. I run the selected graphic through Remove.bg to strip the background, then import it into Vectorizer AI or Adobe Illustrator to convert it to SVG.

My export specifications for print-on-demand:

- 300 DPI minimum
- Transparent PNG background
- sRGB color profile
- Max width 4500 pixels for the largest print area

I keep the master file in a folder labeled by niche and colorway so I can reuse the base graphic across multiple tee colors later.

## Step 4: Build the Pinterest pin

Pinterest favors vertical images. I design every pin at 1000 x 1500 pixels (2:3 aspect ratio). I use Canva for assembly because it lets me duplicate layouts quickly.

My pin template includes:

- Top third: lifestyle mockup of the tee on a model or hanger
- Middle third: close-up of the graphic with a subtle drop shadow
- Bottom third: short headline in a bold sans-serif font, plus my shop name in small caps

I export the pin as a JPG at 85% quality to keep the file under 20 MB, which uploads faster and compresses less aggressively on Pinterest.

## Step 5: Schedule and batch
