# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Sell

I used to draw tee concepts by hand. Now I run a small print-on-demand shop where AI agents handle the heavy lifting, and I spend my time on the parts that actually move revenue: picking niches, pricing, and Pinterest distribution.

Here is the exact workflow I use, with the tools and numbers I rely on.

## The Setup

I use three main tools in a loop:

- **Midjourney** for image generation
- **Adobe Illustrator** for cleanup and vector prep
- **Printful** for fulfillment and mockups

I also run a simple agentic prompt chain through **Claude**: one agent proposes design concepts, a second agent critiques them for print constraints, and a third writes the product titles and Pinterest descriptions.

## Step-by-Step Process

**1. Pick a micro-niche**
I do not target "funny t-shirts." I target something specific, like "weekend trail runners who own rescue greyhounds." Narrow niches convert better on Pinterest because the search intent is clear.

**2. Generate 20 concepts**
I prompt the concept agent with the niche and a style constraint: flat vector art, maximum three colors, no gradients, centered composition. The agent outputs 20 text prompts. I run the best 10 through Midjourney at 1024 × 1024 pixels.

**3. Select three finalists**
I look for designs that read clearly at thumbnail size. If I cannot tell what the shirt says or shows from across a room, I discard it. I usually keep two or three out of ten.

**4. Clean up for print**
I import the chosen image into Illustrator. I trace it to vector, limit the palette to three spot colors, and expand all strokes. Print-on-demand vendors reject files with transparency issues or RGB color profiles, so I convert everything to CMYK and save as a transparent PNG at 300 dpi.

**5. Build the listing**
I upload the PNG to Printful, pair it with a standard unisex cotton tee mockup, and set the retail price at $24.99. My base cost is roughly $12.50, leaving about $8.50 profit per sale before ads.

**6. Create the Pinterest pin**
I design a vertical pin at 1000 × 1500 pixels. The top third shows the tee on a model, the middle third shows a flat-lay detail, and the bottom third contains the product title in a bold sans-serif font. I write the description using the third agent’s output, focusing on search phrases like "greyhound owner gift" or "trail running apparel."

## The Honest Limitation

AI agents are fast, but they default to generic aesthetics. If I do not force strict constraints—three colors, no gradients, bold outlines—the output looks like every other AI tee shop on the platform. I spend more time editing and rejecting designs than I did when I illustrated everything myself. The trade-off is volume versus originality: I can publish 50 designs in an afternoon, but only a few will have a distinct enough look to build a brand around.

If you are building a Pinterest funnel for an automated tee shop, consistency beats perfection. I pin three times a week, link directly to the Printful product page, and let the search algorithm do the rest.
