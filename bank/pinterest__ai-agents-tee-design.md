# AI agents tee design

# How I Use AI Agents to Design T-Shirts for Print-on-Demand

I run a small print-on-demand shop that sells graphic tees. For a long time, the bottleneck wasn’t coming up with ideas—it was producing enough design variations to test what actually sells. I built an AI agent workflow to handle the repetitive production steps so I can focus on picking niches and polishing final files.

Here is the exact process I use, including the tools, file specs, and numbers I track.

## Step 1: Validate a micro-niche before generating anything

I start with a narrow niche instead of a broad one. “Funny cat tee” is too saturated. “Funny cat tee for people who work from home” is a testable segment.

I use a simple agent prompt to generate 20 niche angles based on a seed interest. For each angle, I check:
- Are there at least 15 existing listings on the marketplace I’m targeting?
- Do the top 3 listings have more than 50 reviews combined?
- Is the average price between $22 and $28?

If the numbers don’t line up, I discard the angle and move on. This keeps me from wasting design time on dead markets.

## Step 2: Generate design concepts with AI agents

I use a two-agent setup. The first agent writes image prompts based on the validated niche. The second agent reviews the prompt list and flags anything that violates POD content policies (trademarked phrases, copyrighted characters, low-resolution friendly compositions).

For a recent “minimalist mountain” tee line, my prompt agent produced variations like:

- “Vector illustration of a single pine peak, flat design, white background, limited color palette of navy and cream, t-shirt graphic centered, no text”
- “Geometric mountain range, line art, white background, suitable for DTG printing, 4:5 aspect ratio”

I run these through Midjourney with the parameters `--ar 4:5 --stylize 250 --v 6`. For designs that need readable text, I switch to Ideogram because it handles typography more reliably than Midjourney.

I typically generate 40 to 60 images per niche and shortlist 6 to 8.

## Step 3: Prep files for print production

Print-on-demand vendors require specific file specs. I standardize on:

- **Dimensions:** 4500 x 5400 pixels
- **Resolution:** 300 DPI
- **Color mode:** RGB (most POD providers convert automatically, but I start in RGB)
- **File format:** PNG with transparent background
- **Max file size:** Under 25 MB to avoid upload errors

I upscale selected generations using Topaz Gigapixel or the built-in upscaler in my image editor, then remove the background in Photoshop or Remove.bg. If the design has fine lines, I check it at 100% zoom to make sure nothing disappears when printed on heathered fabric.

## Step 4: Create mockups and list the product

I don’t photograph physical shirts. I use mockup templates from Placeit or Canva. I place the PNG on a unisex heather charcoal tee, front chest placement, and export three images:
1. Front-only mockup
2. Flat lay with the tee folded
3. Lifestyle shot with the tee worn

I upload to Printful, connect it to my Shopify store, and set the retail price at $26.99. The base cost for that tee and print is usually around $15.50, leaving roughly $11.50 gross before transaction fees and ads.

## Step 5: Design the Pinterest pin

Since this content supports Pinterest traffic, I build the pin specifically
