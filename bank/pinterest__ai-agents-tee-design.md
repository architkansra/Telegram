# AI agents tee design

# AI Agent Tee Design: My Automated Workflow for Pinterest-Ready Shirts

I used to spend four hours on a single t-shirt design: sketching concepts, fighting with vector tools, and building mockups by hand. Most of them sat unsold. Now I run an AI agent workflow that takes a niche idea from research to Pinterest-ready pin in about twenty minutes, and I can queue up twenty designs before lunch.

Here is the exact system I use, the tools I rely on, and the one trade-off you need to know before you start.

## What I mean by "AI agents"

I do not mean a single chatbot that spits out a slogan. I mean a chain of automated steps where one output feeds the next. For tee design, my agents handle four jobs: niche research, concept generation, image production, and Pinterest pin assembly. I trigger the chain, review the output, and upload. The agents do the repetitive labor.

## My tool stack

- **Research:** Perplexity or a custom scraping script for trending niche keywords (dog breeds, hobby phrases, local pride statements).
- **Image generation:** Midjourney, Stable Diffusion, or DALL-E. I keep prompts saved in a Notion database so I can reuse winning styles.
- **Vector cleanup:** Adobe Illustrator or Inkscape for converting raster AI output into print-ready files.
- **Mockups:** Placeit or Canva Smartmockups for lifestyle shirt shots.
- **Automation glue:** Make (formerly Integromat) or Zapier to move data between a Google Sheet of ideas and my image generation prompts.
- **Pinterest pins:** Canva for bulk template design.

If you are just starting, you only need three things: an image generator, a mockup tool, and a spreadsheet.

## The step-by-step workflow

### Step 1: Pick a micro-niche
I do not design "funny shirts." I design "funny shirts for left-handed guitarists" or "minimalist trail markers for Pacific Northwest hikers." I keep a running list of fifty micro-niches in a Google Sheet. Each row has: niche name, target audience size estimate, and three keyword phrases.

### Step 2: Generate the concept
I feed the niche keywords into an image generator with a saved prompt template. Example structure:

> "Vector t-shirt graphic, [subject], [style], limited color palette, white background, no text, flat design, high contrast, suitable for screen printing --ar 4:5 --no photorealistic, shading, gradients"

I generate four variations per niche. I look for clean lines and a maximum of four colors. More colors mean higher production costs and more complicated separations.

### Step 3: Clean and vectorize
AI output is usually raster. I trace the best result in Illustrator or Inkscape, expand the paths, and save as both PNG (transparent background) and SVG. I check that the smallest line weight is at least 1 point so it survives printing on fabric.

### Step 4: Build the mockup
I place the vector on a blank tee mockup. I use a front-view flat lay for the product listing and a lifestyle model shot for social. I export the flat lay at 2000 x 2000 pixels and the lifestyle shot at 1500 x 1500 pixels.

### Step 5: Assemble the Pinterest pin
Pinterest performs best with vertical images. I design every pin at 1000 x 1500 pixels (2:3 aspect ratio). The layout is consistent:

- Top third: lifestyle mockup of the tee.
- Middle third: bold, sans-serif text with the niche phrase (e.g., "Left-Handed Guitarist Club").
- Bottom third: small brand
