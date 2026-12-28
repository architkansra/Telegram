# AI agents tee design

# Building an AI Agent Workflow for T-Shirt Design

I run a print-on-demand tee shop, and I use AI agents to handle the design portion of my workflow. Instead of sketching concepts by hand or hiring a freelancer for every new idea, I have a system that generates, filters, and prepares shirt-ready artwork. Here is how it works, step by step.

## Step 1: Pick a Niche With Search Volume

I start with a keyword, not an image. Good niches are specific enough to target a buyer but broad enough to support multiple designs. Examples include "vintage hiking," "minimalist cat owner," or "retro gym rat."

I validate the idea by searching Pinterest and looking at repin counts on top pins. If the top five pins for a keyword each have thousands of saves, the visual style has proven appeal. I save five reference images to a mood board folder.

## Step 2: Run the AI Agent Loop

My agent takes the niche keyword and does the following automatically:

1. Writes 24 image prompts based on the mood board references.
2. Sends those prompts to an image-generation model.
3. Scores each result for composition, contrast, and edge clarity.
4. Keeps the top six images and discards the rest.

I use Midjourney for image generation and a lightweight Python wrapper to handle the prompt batching and scoring. If you do not code, you can replicate the loop manually: generate 24 variations in your image tool of choice, then pick the six with the cleanest silhouettes and the most negative space around the central graphic.

## Step 3: Clean and Format the Artwork

AI images rarely come out print-ready. I take the six selected images into Photoshop and do three things:

- Remove the background using a one-click selection tool.
- Convert the file to a transparent PNG at 4500 x 5400 pixels and 300 DPI. This is the standard print-on-demand canvas size for most fulfillment partners.
- Check the design at 100 percent zoom for stray pixels, smudges, or weird AI artifacts around the edges.

I only upload the single strongest design from the batch. The other five go into an archive folder for future seasons.

## Step 4: Build the Mockup

A plain PNG does not sell on Pinterest. I place the design on a blank tee mockup in Canva. I use a front-view unisex cotton tee in a neutral color like heather gray or black, then add a subtle drop shadow so the graphic pops against the fabric.

I export two versions:
- A square pin at 1000 x 1500 pixels for the main Pinterest pin.
- A vertical lifestyle pin at 1000 x 2000 pixels showing the tee folded or on a hanger.

## Step 5: Publish to Print-on-Demand and Pin

I upload the PNG to Printful and connect it to my Shopify store. I set the retail price at $28, which leaves roughly $8 in profit after base cost and transaction fees.

Then I create a Pinterest pin using the square mockup. The pin description includes the niche keyword and two related terms, for example: "minimalist cat owner tee, funny cat lover gift, simple cat graphic shirt." I link the pin directly to the product page.

One honest limitation: the AI agent can generate fifty designs in an afternoon, but only one or two will actually sell. You still need human judgment to pick the niche, edit the final file, and write the pin description. The agent handles volume; you handle taste.

If you want to scale this, repeat the loop with a new niche every week and keep a spreadsheet of which designs convert. Over time, you will see which visual styles
