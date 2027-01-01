# AI agents tee design

# AI Agents Tee Design: My Pinterest Print-on-Demand Workflow

I build T-shirt design systems that run on Pinterest traffic. The core of the system is a small stack of AI agents that handle prompt writing, image generation, and pin formatting so I can publish a new design every few hours instead of every few days.

Here is how I do it, step by step.

## Step 1: Pick a narrow niche

I do not design "funny shirts." I design shirts for specific micro-audiences: weekend beekeepers, left-handed guitarists, saltwater aquarium hobbyists, night-shift nurses. I keep a list of niches in a database. For each niche, I note three visual motifs and two emotional triggers. Example: beekeepers plus honeycomb plus bee smoker plus pride plus quiet focus.

## Step 2: Use an AI agent to write image prompts

When I add a niche to my list, an automation sends it to an AI writing agent. The agent generates ten image prompts based on a template I saved. A typical prompt looks like:

> Minimalist flat vector illustration of a beekeeper suit and smoker, honeycomb background, cream and ochre color palette, no text, white background, suitable for T-shirt print, 2D, simple shapes

I paste the prompt into Midjourney. I generate four variations, pick the strongest one, and upscale it.

## Step 3: Clean and size the artwork

I download the upscaled image at 4500 by 5400 pixels, 300 DPI. I run it through a background remover to get a transparent PNG. I check the edges for stray pixels and fix them in Photoshop or GIMP. If the AI added gibberish text on the shirt graphic, I discard the image and re-roll the prompt. I do not upload designs with misspelled words or broken lettering.

## Step 4: Build the Pinterest pin

I use Canva to make the pin. Canvas size is 1000 by 1500 pixels. I place the T-shirt mockup on the left and a bold text block on the right that reads something like "Weekend Beekeeper Shirt." I add my shop name in the bottom corner. I export the pin as a PNG under 2 megabytes.

## Step 5: Publish and connect fulfillment

I upload the design to a print-on-demand provider such as Printful or Printify. I set the base price, add my markup, and push the product to my shop. I copy the product link into the Pinterest pin so clickers land on the checkout page. I tag the pin with three niche keywords, for example: beekeeper gift, beekeeping apparel, honey lover shirt.

## Step 6: Repeat with an agent scheduler

I use a scheduling agent to queue pins. I load twenty pins at once and set them to publish one per day across three different boards. Each board covers a broader category, such as "Outdoor Hobby Shirts" or "Gift Ideas for Gardeners."

## The numbers I track

- Designs generated per week: 20 to 30  
- Pins published per design: 3 to 5  
- Average profit per shirt after base cost and platform fees: $8 to $14  
- Pinterest click-through rate I aim for: 0.5 percent to 1 percent  
- Time to go from niche idea to live pin: about 45 minutes once the automation is running

## The honest trade-off

The AI handles the visual draft, but it does not handle brand consistency. If I publish fifty designs across fifty niches, my shop looks like a collection of unrelated images rather than a store with a point of view. I spend extra time grouping designs
