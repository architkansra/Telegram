# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Sell

I run a small print-on-demand shop, and for a long time I was the bottleneck. I spent hours sketching concepts, removing backgrounds, and resizing files for every new listing. I built an AI agent crew to take over the repetitive design work so I can focus on choosing niches and checking quality.

Here is the exact workflow I use, the tools I rely on, and the one trade-off you should know about before you start.

## The agent stack I use

I run a small crew of specialized agents rather than one general chatbot. Each agent has a single job:

- **Research agent:** Scrapes public listing data from Pinterest and Etsy to find recurring phrases, color palettes, and shirt styles in a niche I select.
- **Image agent:** Generates 4 to 6 graphic concepts per prompt using an image-generation model. I prompt for vector-style, flat-color artwork with transparent backgrounds.
- **Upscale agent:** Takes the best concept and increases resolution to 4500 x 5400 pixels at 300 DPI, which is the standard most print providers require.
- **Cleanup agent:** Removes backgrounds and isolates the graphic so it prints cleanly on any shirt color.
- **Mockup agent:** Places the finished design on blank tee templates for front, back, and sleeve views.

I trigger the crew with one niche keyword—for example, "vintage camping humor"—and the agents return a folder of print-ready files in about twenty minutes.

## My step-by-step process

**1. Pick a narrow niche.**  
Broad categories like "funny shirts" are too saturated. I target micro-niches such as "retro beekeeping" or "minimalist mountain town." The research agent looks for phrases that appear on at least five top pins but have fewer than fifty competing listings.

**2. Generate concepts.**  
I give the image agent a prompt like: "Flat vector illustration of a vintage coffee mug with steam forming a mountain range, white background, no text, bold outlines, limited color palette." I usually generate twenty variations and keep the three strongest.

**3. Upscale and clean.**  
The upscale agent outputs PNG files at 300 DPI. The cleanup agent strips the background and saves a transparent version. I check that the lines are clean and there are no stray pixels around the edges.

**4. Build the mockup.**  
I use a 1000 x 1500 pixel vertical canvas for Pinterest. The mockup agent layers the design on a heather gray unisex tee, a black tee, and a cream tee. I add a simple text overlay in a bold sans-serif font that reads something like "Vintage Mountain Coffee Tee" so the pin is understandable at thumbnail size.

**5. Publish and link.**  
I upload the design to my print-on-demand provider, set the retail price usually between $24 and $28 depending on the base cost, and publish the Pinterest pin with a direct link to the product page. I write the pin description using the same niche keywords the research agent found.

## Pinterest-specific details

Pinterest favors vertical images with a 2:3 aspect ratio. I export every pin at 1000 x 1500 pixels. The design occupies the top two-thirds of the pin, and the text overlay stays in the bottom third so it is not covered by the Pinterest interface. I save the board to a niche-specific board rather than a generic "T-Shirts" board, which helps the algorithm categorize the pin correctly.

## The honest limitation

The biggest trade-off is quality control versus speed. My agents can produce a full collection in under an hour, but they occasionally
