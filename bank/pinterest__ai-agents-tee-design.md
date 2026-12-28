# AI agents tee design

# How I Use AI Agents to Design T-Shirts for Pinterest-Driven Sales

I run a print-on-demand tee shop where most of my traffic comes from Pinterest. Instead of drawing every shirt myself, I use AI agents to generate the base artwork, then I turn those images into vertical pins that link back to my store.

## 1. Pick one narrow niche

I start by searching Pinterest for specific tee concepts, such as "minimalist hiking tee" or "vintage cat illustration." I look at which pins have high repin counts and save ten examples to a secret board. I stick to one niche per board so the algorithm learns what my audience wants. Broad categories like "funny shirts" get lost; specific micro-niches perform better.

## 2. Generate the base design with an AI agent

I use Midjourney for most of my artwork, though Ideogram works well when I need legible text inside the design. My standard prompt structure is:

- Subject: one clear object or scene
- Style: flat vector, line art, or watercolor
- Background: white or transparent
- Parameter: `--ar 4:5` for Pinterest’s preferred vertical ratio

Example prompt: `a single-line drawing of a coffee cup with steam forming a mountain range, white background, minimal vector style, no shading --ar 4:5`

I generate four variations, pick the strongest one, and upscale it to at least 4500 by 5400 pixels so the print quality holds up on a tee.

## 3. Clean up the file for print

Raw AI output usually needs fixing. I open the upscaled image in Adobe Illustrator or Inkscape and:

- Trace the image to vector paths
- Remove stray pixels or background smudges
- Check that lines are at least 1 point thick so they survive screen printing or DTG

I export the final file as a transparent PNG under 20 MB, which is the upload limit for most print-on-demand providers.

## 4. Build the product mockup

I upload the PNG to Printful or Printify and place it on a unisex cotton tee. I use the platform’s mockup generator, but I always download the result and re-edit it in Canva. I add a subtle drop shadow behind the shirt so it pops against Pinterest’s white feed, and I keep the design centered on the chest rather than wrapping it around the sides.

I price the tee at $26 to $30, which leaves roughly $4 to $7 profit per unit after production and shipping costs.

## 5. Create the Pinterest pin

Pinterest favors vertical images, so I design the pin at 1000 by 1500 pixels. My layout is:

- Top 60 percent: lifestyle mockup of someone wearing the tee
- Bottom 40 percent: solid color block with short text, such as "Mountain Coffee Tee"
- Link: direct URL to the product page

I save the pin to the niche board I created in step one, write a description that includes the niche keyword twice, and set the destination to the exact product page, not my homepage.

## 6. Automate the pinning schedule

I use Tailwind to schedule pins. I queue one new pin per day for each design, spaced across morning and evening slots. I also enable Tailwind’s SmartLoop so the best-performing pins repin themselves every 30 to 60 days without manual effort.

If I want to go further, I connect my store to Pinterest through a catalog feed so new tees appear as shoppable pins automatically.

## The honest trade-off

The limitation is that AI-generated designs can look generic if you publish them straight from the generator. I spend at least 20 minutes refining
