# AI agents tee design

# AI Agent Tee Design: My Automated Workflow

I run a print-on-demand tee operation where AI agents handle the heavy lifting of design production. Instead of sketching every concept by hand, I use a small stack of AI tools and an automation agent to generate, upscale, and queue shirt graphics for fulfillment. Here is the exact system I use.

## Step 1: Pick a narrow niche

I start by identifying a micro-niche with consistent search volume but limited design saturation. Examples include specific dog breeds, obscure hobby combinations, or regional pride motifs. I avoid broad categories like "funny t-shirts" because the competition drives ad costs up and organic reach down. I keep a running spreadsheet of 20 to 30 niche keywords and check monthly search volume before committing to a design batch.

## Step 2: Generate designs with AI agents

My agent workflow runs through a no-code automation platform connected to an image generation API. I feed the agent a prompt template, and it outputs four variations per concept.

Typical prompt structure:
- Subject: "vintage line-art illustration of a border collie herding sheep"
- Style: "minimalist, white background, thick clean outlines, no shading"
- Format: "centered composition, suitable for chest print, vector aesthetic"

I set the agent to generate at 4500 x 5400 pixels at 300 DPI, which meets the requirements of most print-on-demand providers. The agent saves each batch to a cloud folder and logs the prompt, seed number, and output file name in a tracking sheet.

## Step 3: Clean up and vectorize

Raw AI output rarely goes straight to print. I import the best variation into a vector editor and trace the lines to ensure crisp edges at any size. I also check for common AI artifacts: extra fingers, melted shapes, or stray pixels around the edges. This cleanup takes roughly 10 to 15 minutes per design.

For text-based tees, I do not rely on the image generator for lettering. AI still struggles with consistent typography, so I set the type myself in Canva or Illustrator using a licensed font, then layer it over the AI-generated graphic.

## Step 4: Upload to print-on-demand

I connect my store to a print-on-demand provider such as Printful or Printify. Each design gets its own product listing with a mockup generated from the provider’s library. I typically list the unisex cotton tee at $27.99. With a base cost around $12.50 plus fulfillment fees, the net profit per shirt lands between $7 and $9 depending on the sales channel.

I enable automatic fulfillment so that when an order comes in, the provider prints and ships it without manual intervention.

## Step 5: Create the Pinterest pin

For Pinterest, I design a vertical pin at 1000 x 1500 pixels. I place the tee mockup in the center third of the pin, add a short bold headline in a readable sans-serif font, and include a subtle call-to-action button graphic. I link the pin directly to the product page. I batch-create 10 to 15 pins per design set and schedule them to publish over several weeks.

## One honest limitation

The agent cannot reliably judge whether a design will actually sell. It can produce hundreds of graphics, but market validation still requires real data—click-through rates, add-to-cart events, and actual sales. I have run batches of 50 AI-generated designs where only two or three generated consistent revenue. Automation speeds up production, but it does not replace the need to test and iterate based on buyer behavior.
