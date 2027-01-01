# AI agents tee design

# How I Use AI Agents to Design and Sell T-Shirts on Pinterest

I started using AI agents to design t-shirts after I spent three weekends hand-drawing concepts that sold zero copies. Now I run a repeatable system where software handles the image generation, background removal, and mockup placement while I focus on niche selection and Pinterest distribution.

Here is the exact workflow I use, with the tools and numbers I track.

## 1. Pick a micro-niche before opening any design tool

I do not design for broad categories like "funny shirts" or "dog lovers." I design for sub-niches with searchable intent on Pinterest, such as "minimalist hiking trail maps" or "vintage bookstore cat illustrations."

My process:
- Open Pinterest and type a broad keyword into the search bar.
- Note the suggested search terms that appear below the bar.
- Save 30 to 50 pins in a secret board to study color palettes, composition, and text placement.
- Look for pins with high repin counts but low competition in the product grid beneath them.

If I cannot find at least 20 existing pins in a sub-niche, I skip it. That number tells me there is enough demand to validate interest without a flooded market.

## 2. Generate designs with AI agents

I use an automation agent—typically a workflow builder like n8n or Make—to chain together image generation and post-processing. The agent receives a prompt I write, sends it to an image model, and routes the result through an upscaler and background remover.

My standard prompt structure for t-shirt graphics:

```
[Subject], flat vector illustration, isolated on white background, minimal detail, [color palette], no shading, t-shirt design, white space for negative area
```

Example: "Coffee cup with steam forming a book spine, flat vector illustration, isolated on white background, minimal detail, navy and cream, no shading, t-shirt design, white space for negative area."

I run batches of 12 to 20 prompt variations per agent session. From those, I usually keep 3 to 5 designs that have clean lines and clear negative space around the edges.

## 3. Clean up and build mockups

AI output is rarely print-ready straight from the generator. I take the selected images into Canva or Photoshop to:
- Remove any remaining background artifacts.
- Check that text, if any, is spelled correctly. AI agents still misspell words frequently, so I avoid typography-heavy designs or fix letters manually.
- Export a transparent PNG at 4500 x 5400 pixels for print fulfillment.

For Pinterest pins, I use a 2:3 vertical aspect ratio (1000 x 1500 pixels). I place the cleaned design on a flat-lay mockup using Canva Smartmockups or Placeit, add a simple text overlay with the design name, and save the pin image as a JPG at 72 dpi.

## 4. Publish and connect to fulfillment

I upload the design to a print-on-demand provider such as Printful or Printify, set the product to a unisex cotton tee, and publish it to my storefront. When an order comes in, the provider handles printing and shipping automatically.

I price shirts so the base cost plus shipping leaves me roughly $8 to $12 profit per unit after platform fees. I track this in a spreadsheet by design ID so I can kill underperforming graphics after 30 days without sales.

## 5. Create the Pinterest pin

The pin itself is a product image, not a lifestyle photo. I upload the 1000 x 1500 mockup JPG to Pinterest with:
- A title that matches the niche keyword (for example,
