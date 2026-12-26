# AI agents tee design

# How I Use AI Agents to Design T-Shirts for Print-on-Demand

I spend most of my design time staring at a grid of AI-generated t-shirt mockups rather than drawing vectors. Over the last few years, I built a small pipeline where AI agents handle the repetitive parts of tee design—niche research, prompt writing, image generation, and mockup placement—while I make the final calls on what actually gets listed.

Here is the exact workflow I use, with the tools and numbers I rely on.

## What I mean by "AI agents" for tee design

An AI agent, in my setup, is not a single chatbot. It is a chained workflow. One agent scans low-competition niches, another writes image prompts based on those niches, a third generates the artwork, and a fourth strips backgrounds and drops the design onto a blank tee mockup. I trigger the chain manually or through a no-code automation tool, then review the output.

I do not let the agents publish anything. They produce candidates. I decide what becomes a product.

## Step 1: Pick a narrow niche

Broad categories like "funny t-shirts" are saturated. I target micro-niches with specific visual language. Examples that have worked for me:

- Vintage trail markers for Pacific Northwest hikes
- Minimalist botanical line drawings of houseplants
- Retro 1970s typography for coffee roasters

I validate a niche by searching the marketplace and checking how many results appear for the core keyword. If I see fewer than 2,000 listings with under 500 reviews on the top sellers, I treat it as worth testing.

## Step 2: Run the design agent chain

My current stack looks like this:

1. **Niche angle generator:** I use a large language model to turn a niche into 10 visual concepts. For "Pacific Northwest hiking," it might suggest weathered trail signs, moss-covered pinecones, and topographic contour lines.
2. **Image generator:** I feed those concepts into Midjourney with settings I keep constant: `--ar 4:5 --stylize 250 --v 6`. I generate 50 variations per concept and keep the five that read clearly at thumbnail size.
3. **Background removal:** I run the selected images through Remove.bg or Photoshop’s select-subject tool to isolate the artwork on a transparent background.
4. **Mockup placement:** I place the cleaned artwork on a blank tee template in Canva or Photoshop. I size the design to 12 inches wide at 300 DPI, which is the standard print area for most direct-to-garment providers.

## Step 3: Design the Pinterest pin

Pinterest is a vertical discovery engine, so my pins are built for a 2:3 aspect ratio. I export images at 1000 x 1500 pixels.

Each pin contains three layers:

- **Hero image:** A close-up of the tee mockup, centered in the upper two-thirds.
- **Text overlay:** A short, high-contrast phrase in a bold sans-serif font. I keep it under five words. Example: "TRAIL MARKER TEE."
- **Brand mark:** A small logo or shop name in the bottom corner, opacity set to 40 percent so it does not compete with the design.

I save the pin as a PNG and upload it to the board that matches the niche. I link the pin directly to the product listing, not to a general shop page.

## Step 4: List and fulfill

I connect my store to a print-on-demand provider such as Printful or Printify. When an order comes in, the provider prints and ships the tee. I do not hold inventory.

My pricing rule: I set the
