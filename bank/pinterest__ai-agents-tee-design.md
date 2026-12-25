# AI agents tee design

# How I Build AI Agent Workflows for T-Shirt Designs

I run a print-on-demand tee shop, and I use AI agents to handle the design loop from concept to upload. It took me about three weeks to settle on a repeatable system, and the numbers below are what I actually track.

## The tools I use

- **Midjourney** for image generation
- **Leonardo.ai** for upscaling and background cleanup
- **Canva** for mockup composition
- **Printify** for fulfillment and shop connection
- **Zapier** to move approved files from my design folder to the print provider

I work at **4500 x 5400 pixels at 300 DPI**, export PNG files with transparent backgrounds, and keep the color profile in sRGB so colors don’t shift between screen and fabric.

## My step-by-step process

**Step 1: Pick a narrow niche.**  
I do not design “funny shirts.” I design “minimalist trail maps for Pacific Northwest hikes” or “vintage botanical illustrations for houseplant owners.” A tight niche gives the AI agent clearer parameters and reduces the number of variations I need to test.

**Step 2: Generate the base art.**  
I run 20 to 30 image variations in Midjourney using a saved prompt template. I look for clean line work, high contrast, and plenty of negative space around the edges so the design prints well on both small chest logos and oversized back prints.

**Step 3: Let the agent clean and prep.**  
I send the best three outputs through an automated workflow: background removal, contrast normalization, and a check for stray pixels. If a file fails the agent’s quality gate, it gets flagged for manual review instead of hitting the shop.

**Step 4: Mock it up.**  
I place the design on five shirt colors—usually black, white, navy, heather gray, and one accent color like forest green or burnt orange. I use Canva’s smart mockups so the fabric folds look realistic without hiring a photographer.

**Step 5: Price and publish.**  
A standard unisex tee costs me about $12.50 to produce and ship. I list it at $24.99, which leaves roughly $8.50 before platform fees. I only publish designs that clear at least a 25 percent margin after fees.

## The honest trade-off

AI agents handle repetition well, but they struggle with typography and precise text placement. If a design depends on a specific slogan or font kerning, I still fix it by hand in Canva before it goes live. Fully automated text-on-apparel usually looks amateur, so I treat the agent as a production assistant, not a replacement for a final design review.

## Why this works for Pinterest

Pinterest users save tee designs they can picture wearing. I create vertical pins at **1000 x 1500 pixels**, show the flat-lay mockup in the top two-thirds, and put a short benefit line in the bottom third—something like “Minimalist trail map tee, unisex fit.” The pin links directly to the product page, so a save turns into a shop visit without an extra landing page.

If you are building the same system, start with one niche, lock your pixel dimensions, and let the agent handle the boring cleanup. Your job is choosing which designs deserve to be printed.
