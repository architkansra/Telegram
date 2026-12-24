# AI agents tee design

# AI Agents for Tee Design: My Print-on-Demand Workflow

I run a print-on-demand tee shop, and for years I designed every shirt by hand or paid freelancers to do it. Now I use AI agents to generate, vet, and prep designs before they ever reach a mockup. This is the exact system I use, with the tools, numbers, and trade-offs included.

## What I mean by "AI agents"

I do not mean typing one prompt into a chatbot and hoping for the best. I mean a short chain of specialized steps: an idea agent checks demand, an image agent draws the graphic, a copy agent writes the title and tags, and a prep agent cleans the file for print. Each step has a specific tool and a pass/fail criteria.

## The tools I use

- **Ideogram** or **Midjourney** for the base graphic (Ideogram handles text inside images better; Midjourney wins on texture and style)
- **Vectorizer.ai** or **Upscayl** to convert raster output to print-ready vector or high-resolution PNG
- **remove.bg** or Photoshop to strip backgrounds to transparent
- **Canva** or **Placeit** to build product mockups
- **Printful** or **Printify** for fulfillment and shipping
- **Etsy** or **Shopify** as the storefront
- **eRank** or **Marmalead** to check search volume and competition before I design anything

## My step-by-step workflow

**Step 1: Validate the niche first.**  
I search a keyword like "vintage camping tee" or "minimalist dog dad shirt" and look for at least 1,000 monthly searches with fewer than 500 competing listings. If the numbers do not line up, I do not design it.

**Step 2: Run the image agent.**  
I generate 40 to 60 variations using a prompt structure like this:

> Vector-style t-shirt graphic, [subject], centered composition, white background, bold outlines, limited color palette, no shading, suitable for DTG printing, --no photorealistic, no text, no watermark

I keep only the three designs that read clearly at thumbnail size.

**Step 3: Clean and prep the file.**  
I upscale the winner to at least 4500 x 5400 pixels at 300 DPI, remove the background, and save as a transparent PNG. Most print providers reject files under 2000 pixels on the shortest side, so I never upload anything smaller.

**Step 4: Write the listing data.**  
I use a separate prompt to generate five title variations and twenty tags, then I pick the ones with the highest search score and lowest competition from my keyword tool.

**Step 5: Build the mockup.**  
I place the design on a unisex heather tee, a women's v-neck, and a hoodie. I export three mockups at 2000 x 2000 pixels for the listing gallery.

**Step 6: Publish and set pricing.**  
I list the tee at a base price of $24.99 to $28.99, depending on the garment. My target profit after platform fees and fulfillment costs is at least $8 per sale.

## One honest limitation

AI agents are fast at volume, but they are bad at consistency. If I need ten shirts in the same art style for a collection, the image agent will drift between batches. I spend extra time hand-editing or re-prompting to keep the line cohesive, which eats into the time savings.

## How I use this for passive income

Once a design is live, the fulfillment partner handles
