# AI agents tee design

# AI Agents for T-Shirt Design: My End-to-End Workflow

I start every tee design with a prompt, not a sketch. Over the last couple of years, I have built a repeatable pipeline where AI agents handle the heavy lifting between a niche idea and a Pinterest-ready product pin. The system works because each step has fixed inputs and outputs, so I am not guessing what to do next.

## The tool stack I use

- **Midjourney** for illustration and graphic concepts
- **Ideogram** when the design needs legible text on the shirt
- **remove.bg** for stripping backgrounds to transparent PNGs
- **Topaz Gigapixel AI** for upscaling to print resolution
- **Canva** for mockup assembly and Pinterest pin dimensions
- **Printful** or **Printify** for fulfillment and mockup generation
- **Pinterest** as the traffic layer, using 1000 x 1500 px vertical pins

## My design-to-pin workflow

**Step 1: Lock a micro-niche.**  
I do not design "funny shirts." I design for "left-handed guitar repair technicians" or "night-shift librarians." A narrow niche reduces competition and makes Pinterest keywords easier to target. I write down five niche phrases before opening any AI tool.

**Step 2: Generate 20 to 30 concept variations.**  
I run a base prompt through Midjourney with an aspect ratio of `--ar 4:5`, which matches Pinterest’s preferred vertical format. A typical prompt looks like:  
`vintage embroidery patch of a soldering iron and circuit board, minimalist, flat vector, white background, limited color palette --no photorealistic, text, watermark --ar 4:5`

**Step 3: Select and upscale.**  
I pick three outputs, upscale them to at least 4500 x 5400 pixels at 300 DPI. That resolution covers direct-to-garment printing on most fulfillment platforms without pixelation.

**Step 4: Clean the file.**  
I run the image through remove.bg, then inspect the edges in Canva. If the AI left halo artifacts around the graphic, I erase them manually before saving a transparent PNG.

**Step 5: Build the mockup and pin.**  
I upload the PNG to Printful’s mockup generator, choose a unisex cotton tee, and download the lifestyle mockup. Then I place that mockup into a 1000 x 1500 px Canva template, add a short benefit line in the pin copy, and export as a PNG.

**Step 6: Publish and link.**  
I publish the design to my store, copy the product URL, and create a Pinterest pin pointing to that product page. The pin image uses the same mockup so the click expectation matches the landing page.

## Numbers I track

- **Designs per week:** 8 to 12 finished pins
- **AI generation cost:** roughly $0.04 to $0.12 per finished graphic, depending on upscaling and rerolls
- **Time per design:** about 25 minutes once the niche is chosen
- **Pinterest pin size:** 1000 x 1500 pixels
- **Print file size:** 4500 x 5400 pixels at 300 DPI

## The honest limitation

AI agents are excellent at generating options, but they are weak at trademark and copyright checks. I have had designs flagged because the AI unknowingly reproduced a protected logo or phrase inside a graphic. I now run every final concept through a quick search of the USPTO database and avoid
