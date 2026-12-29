# AI agents tee design

# How I Use AI Agents to Build a T-Shirt Design Pipeline for Pinterest

I started making t-shirt designs because I needed something I could produce once and keep selling. Pinterest became the traffic source because users go there looking for exactly what a tee design offers: outfit ideas, gift concepts, and niche aesthetics. I don’t design everything by hand anymore. I use AI agents to handle the repeatable parts of the workflow, then I publish vertical pins that link back to the product.

Here is the exact system I run.

## Step 1: Pick Evergreen Micro-Niches

I avoid broad categories like “funny t-shirts.” Instead, I target specific identities and hobbies: registered nurses, bass anglers, backyard chicken keepers, new homeowners, and specific dog breeds. Each niche gets its own Pinterest board and a small product collection.

Before I generate anything, I check Pinterest search for the niche. I look for terms that return clean, design-friendly results and have room for a vertical pin to stand out. I write down 10 to 15 seed phrases per niche, then use those phrases as inputs for the next step.

## Step 2: Let an AI Agent Draft Design Briefs

I feed my seed phrases into a text-based AI agent and ask it to generate 20 design briefs per niche. Each brief includes:

- The central graphic (e.g., “minimalist outline of a stethoscope shaped like a heart”)
- The color palette (usually two to three colors max, because screen-printing costs more with every additional color)
- The placement (chest pocket, full front, or back)
- The shirt color that makes the graphic pop

I save these briefs in a spreadsheet. One row per design. Columns for niche, brief, image file, mockup link, pin URL, and product link. This spreadsheet is the backbone of the system. If I stop designing for a month, the sheet still tells me what to publish next.

## Step 3: Generate the Graphics

I run the briefs through image generators. I use Ideogram when the design needs legible text because it handles typography better than most tools. I use Midjourney for illustrative styles and DALL-E 3 when I need a specific composition described in plain language.

Typical prompt structure I reuse:

> Vector t-shirt graphic, [subject], [style], limited color palette of [colors], white background, no shading, centered composition, suitable for screen printing, flat design --ar 4:5

I generate four variations per brief, pick the cleanest one, and upscale it to at least 4500 x 5400 pixels. That resolution works for both print-on-demand fulfillment and Pinterest’s vertical pin format.

## Step 4: Clean and Vectorize

AI output is rarely print-ready straight out of the box. I open the chosen image in Adobe Illustrator or Inkscape, trace it to vector, and delete the background. I check that any text is spelled correctly and that lines are thick enough to survive printing on fabric.

If the design is text-heavy, I sometimes rebuild the typography from scratch in Canva or Illustrator rather than trying to fix AI-generated lettering. This step takes 10 to 20 minutes per design, but it prevents the most common customer complaint: a blurry or misprinted shirt.

## Step 5: Build Pinterest-Optimized Mockups

I place the finished graphic on a t-shirt mockup. I use Placeit, Canva, or a free Photoshop mockup template depending on the niche. For Pinterest, I export the mockup as a vertical image sized 1000 x 1500 pixels.

I do not use plain product photos. Pinterest users save aspirational images, so
