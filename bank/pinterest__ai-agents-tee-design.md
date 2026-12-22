# AI agents tee design

# AI Agent Tee Design: My Print-on-Demand Workflow

I run a print-on-demand tee shop that relies on AI agents to handle the design volume I could never produce by hand. The system is not fully autonomous—I still make the final call on every upload—but the agents handle concept generation, file formatting, and mockup staging so I can focus on niche selection and quality control.

Here is the exact workflow I use, with the tools and numbers I work with.

## What I mean by "AI agents"

I do not just type one prompt into an image generator and call it a day. I run a small pipeline where different tools handle different jobs:

- **Concept agent**: Drafts 10–15 design variations based on a niche keyword.
- **Format agent**: Strips backgrounds, upscales resolution, and converts files to print-ready PNGs.
- **Listing agent**: Generates mockups and writes basic titles and tags.

I connect them manually through a sequence of tools rather than a single black-box app. That way I can inspect the output at every step.

## My tool stack

- **Midjourney**: Primary image generation. I use aspect ratio `--ar 4:5` and stylize `--s 250` for clean, centered graphic tee art.
- **Ideogram**: Used when a design needs legible text. Midjourney still misspells words too often for shirt fronts.
- **Canva**: Layout and text placement. I set the canvas to 4500 x 5400 pixels at 300 DPI, which is the standard print file size for most POD providers.
- **Remove.bg**: Background removal for transparent PNG files.
- **Topaz Gigapixel AI**: Upscaling when an AI-generated image is under 2000 pixels on the short edge.
- **Printful / Printify**: Fulfillment and mockup generation. I sync designs directly to my shop.

## Step-by-step process

**1. Pick a narrow niche**
I search for sub-niches with fewer than 500 competing listings on the marketplace I am targeting. Broad categories like "funny dog shirts" are too saturated. I look for angles like "vintage gearhead welding humor" or "minimalist houseplant parent." Narrower niches convert better because the buyer feels the design was made specifically for them.

**2. Generate concepts**
I run 12 to 20 prompts per niche. Each prompt specifies the illustration style, color palette (usually no more than 3–4 colors to keep screen-printing costs low), and shirt color contrast. I save the best 3–4 outputs per niche.

**3. Clean and format**
I remove the background, upscale to at least 4500 pixels on the shortest side, and place the graphic on a blank canvas in Canva. If the design includes text, I rebuild the typography in Canva rather than trusting the AI text output.

**4. Create mockups**
I generate six mockups per design: front view, back view, flat lay, and three lifestyle shots. Consistent mockup styling across a shop makes the brand look professional even when the designs are AI-generated.

**5. Upload and list**
I upload the PNG to my POD provider, set the retail price between $24 and $28, and write a title that includes the niche keyword plus one secondary descriptor. I aim for a profit of $6 to $9 per shirt after platform and fulfillment fees.

## Numbers I track

- **Designs produced per week**: 20 to 30
- **Tool cost per design**: roughly $0.40 to $0.70 across image generation, upscaling, and background removal
- **Time from concept to live listing**: about
