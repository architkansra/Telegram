# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Sell

I started using AI agents for tee design because I was tired of spending six hours on a single graphic that might not sell. My current setup runs like an assembly line: an agent generates the concept, another handles the cleanup, and I only step in for the final approval and upload. Here is the exact workflow I use, with the numbers and tools attached to each step.

## Step 1: Pick a Narrow Niche First

I do not design "funny t-shirts." I design for micro-niches like "weekend beekeepers who drink too much coffee" or "left-handed guitar players with dogs." A narrow niche means less competition on Pinterest and Etsy, and the AI prompts work better because they are not fighting generic clutter.

I keep a running list of 10 to 15 sub-niches in a spreadsheet. Before I generate anything, I check if there are at least 500 to 1,000 monthly searches for the core keyword. If there is no search volume, I skip it.

## Step 2: Generate the Core Art with an AI Agent

I use Midjourney for illustration work and Ideogram when the design needs clean text inside the graphic. I run the prompts through a simple AI agent workflow that batches 20 to 30 variations at once.

Example prompt structure I reuse:

```
/imagine prompt: vintage screen print t-shirt graphic, [niche] theme, muted color palette, flat vector style, white background, no shading, high contrast, --ar 4:5 --v 6 --no photorealistic, text, watermark, logo
```

I generate in batches of 24. From those 24, I usually keep three or four that have clear silhouettes and enough negative space around the edges for a clean tee print.

## Step 3: Clean and Format the File

Raw AI output is rarely print-ready. I take the chosen image into Photoshop (or GIMP if I am working offline) and do three things:

1. Remove the background completely so it is a transparent PNG.
2. Upscale to 4500 × 5400 pixels at 300 DPI. This is the standard I use because most print-on-demand vendors reject anything smaller.
3. Convert to sRGB color profile so the colors do not shift when they hit the fabric.

I save the final file as `designname_TEE.png` and keep a master folder organized by niche. If I skip the upscale step, the print comes out pixelated on the actual shirt. I learned that the hard way after one refund.

## Step 4: Build the Mockup

I do not photograph shirts. I use Placeit or Canva to drop the transparent PNG onto a blank tee mockup. I choose a heather gray or black unisex tee because those two colors convert best in my experience.

I export the mockup at 1000 × 1500 pixels, which is the 2:3 vertical ratio Pinterest prefers for design pins. I add a short text overlay directly on the pin image—usually three to five words max—using a bold sans-serif font so it reads on mobile.

## Step 5: Upload to Print-on-Demand

I connect Printify to my Shopify store, though Etsy works the same way. I upload the PNG, select the garment (usually a standard unisex cotton tee), set the print area to 11 × 11 inches centered on the chest, and price the shirt between $24 and $28.

My target profit after the base cost and platform fees is $8 to $10 per shirt. If the base cost plus shipping pushes the retail price above $32, I
