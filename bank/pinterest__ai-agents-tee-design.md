# AI agents tee design

# Building an AI Agent Workflow for T-Shirt Design Pins on Pinterest

I run a print-on-demand tee shop where most of my traffic comes from Pinterest. Instead of designing every shirt by hand, I built a loop of AI agents that handle the heavy lifting—from concept to pin-ready mockup—so I can publish new designs without sitting at a desk for hours.

## The Tools I Use

I rely on a specific stack that keeps the process automated and repeatable:

- **Image generation:** Midjourney or Ideogram for the base artwork. Ideogram handles text inside the design better; Midjourney wins on texture and style consistency.
- **Upscaling:** Topaz Gigapixel or the built-in upscaler in the design tool to hit 4500 x 5400 pixels at 300 DPI, which is the standard for most print-on-demand tee files.
- **Background removal:** remove.bg API, triggered automatically once an image is approved.
- **Mockups:** Placeit or Canva Smart Mockups to drop the design onto a blank tee.
- **Pin design:** Canva with a saved template sized at 1000 x 1500 pixels (the 2:3 vertical ratio Pinterest prefers).
- **Automation glue:** Make or Zapier to move files between folders and trigger the next step when a design is marked "ready."
- **Scheduling:** Tailwind or the native Pinterest scheduler to queue pins in batches.

## My Step-by-Step Process

**Step 1: Pick a narrow niche.**  
I search Pinterest for underserved tee niches—specific dog breeds, hobby combinations, or occupation-based humor. I look for pins with high save counts but low competition in the actual product listings. I keep a spreadsheet with 10 to 15 niche ideas at a time.

**Step 2: Generate the base design with an AI agent.**  
I write a prompt that specifies style, color limit, and placement. Example: "Vector-style t-shirt graphic, vintage hiking badge, pine tree and mountain silhouette, max 4 colors, white background, centered composition, no text." The agent outputs four variations. I pick the one with clean lines and easy separation.

**Step 3: Clean and prep the file.**  
I upscale the chosen image to 4500 x 5400 pixels, then run it through background removal. I check the edges on a dark tee mockup to make sure no halo remains. If the design has text, I proofread it manually—AI still misspells words.

**Step 4: Build the Pinterest pin.**  
I place the tee mockup into my Canva pin template. I add a short headline in a bold, readable font, usually under six words. I include the niche keyword in the overlay text because Pinterest reads image text for search. I export as a PNG, under 2 MB.

**Step 5: Publish and list.**  
I upload the design to my print-on-demand provider (Printful or Printify), set the retail price—usually between $24 and $28 for a standard tee—and copy the product link into the Pinterest pin. I schedule the pin to go live during high-traffic windows and add it to a relevant board with at least 10 other pins in the same niche.

**Step 6: Batch and repeat.**  
I run this loop in batches. One session produces five designs and fifteen pins. I schedule them over two to three weeks so the board stays active without daily manual work.

## Numbers I Track

I watch three metrics per design cycle:

- **Click-through rate:** I aim for at least 0.5% to 1% on Pinterest pins. Below that, I refresh the headline
