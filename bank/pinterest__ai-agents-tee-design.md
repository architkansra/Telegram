# AI agents tee design

# I Let AI Agents Design My T-Shirt Line—Here’s the Exact Workflow

I run a small print-on-demand tee shop, and for the last few design cycles I’ve stopped drawing everything by hand. Instead, I use a chain of AI agents to move from niche idea to uploaded listing in under an hour per design. It isn’t fully passive, and it isn’t magic, but it removes the blank-canvas problem that used to stall my shop for weeks.

Here is how I do it, tool by tool.

## Step 1: Feed a research agent a narrow niche

I start by asking a large language model to find micro-niches with specific hobby overlap. I don’t ask for “funny t-shirts.” I ask for intersections like “beekeeping + vintage motorcycle culture” or “urban balcony gardening + 1990s minimalism.” The agent returns a list of 10 keyword phrases, estimated audience interests, and three visual directions for each.

I pick one, note the exact keywords, and move to image generation. I keep a spreadsheet where I log the niche, the date-free design ID, and which shirt color performed best, so I can repeat what works without guessing.

## Step 2: Generate the core artwork with an image agent

I use Midjourney for most tee artwork, though I switch to Ideogram when the design needs clean typography. My prompt template looks like this:

```
/imagine prompt: [subject], flat vector illustration, minimal detail, white background, no text, no shading, centered composition, [color palette] --ar 4:5 --stylize 250 --v 6
```

For a beekeeping/motorcycle tee, I might generate a bee wearing a leather riding cap, rendered in three colors only: cream, rust, and charcoal. I generate 20 variations, upscale the four strongest, and discard the rest. I never use the first image that looks “good enough.” Print-on-demand requires clean edges, so I look for designs with solid fills and minimal anti-aliasing noise.

## Step 3: Run a critic agent before production

Before I touch the file in a graphics editor, I paste the image description and the niche keywords into a second LLM instance acting as a trademark and print-quality reviewer. It checks for:

- Accidental brand names or celebrity likenesses
- Overly complex gradients that will break on direct-to-garment printing
- Text placement that would get cut off on a pocket tee

If the critic flags anything, I revise the prompt and regenerate. This step has saved me from at least one rejected listing per month.

## Step 4: Vectorize and prep the file

I download the upscaled PNG, remove the background using remove.bg, then run it through Vectorizer.ai to convert it to SVG. I open the SVG in Inkscape (free) to clean stray nodes and confirm the design sits within a 4500 x 5400 pixel print area at 300 DPI. I export a transparent PNG and a mockup-ready JPG.

If the design has text, I rebuild the typography in Canva using a licensed font rather than relying on the image generator’s letter shapes, which are often misspelled or unreadable at small sizes.

## Step 5: Batch mockups with an automation agent

I use Placeit (or Canva’s smart mockups) to drop the same design onto five base products: unisex black tee, heather gray tee, white tee, tote bag, and crewneck sweatshirt. I set the camera angle to “flat lay” for all five so the shop looks consistent. I download the images at 2000 x 2000 pixels, which is enough for marketplace thumbnails without bloating
