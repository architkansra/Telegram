# AI agents tee design

# How I Use AI Agents to Design T-Shirts for Print-on-Demand

I design and sell t-shirts through an automated print-on-demand system. My workflow relies on AI agents to handle image generation, background removal, and mockup creation so I can publish designs without holding inventory.

Here is the exact process I use, with the tools and numbers behind it.

## Step 1: Pick a Narrow Niche
I avoid broad categories like "funny t-shirts." Instead, I target specific micro-niches—examples include vintage camping gear, particular dog breeds, or coffee roasting terminology. Narrow niches face less competition on Pinterest and convert better because the buyer sees something made specifically for them.

## Step 2: Generate the Core Art with an AI Agent
I use Midjourney for the initial illustration. A typical prompt structure looks like this:

`vintage enamel pin style illustration of a border collie wearing hiking gear, minimal vector art, white background, flat colors, no shading, --ar 4:5 --v 6`

I generate four variations, pick the strongest composition, and upscale it. If the design needs clean typography, I switch to Ideogram because it renders text more reliably than image-only models.

## Step 3: Clean and Vectorize
AI output is usually a raster image, which prints poorly at large sizes. I run the upscaled image through Vectorizer.ai to convert it to SVG, then open the file in Photopea (a free browser-based Photoshop alternative) to fix stray pixels and adjust line weight. This step takes about ten minutes per design.

## Step 4: Remove the Background and Build the Mockup
I strip the background using remove.bg, then place the transparent PNG onto a blank apparel template in Canva. I order physical samples from my print provider once per quarter to check color accuracy, but for daily workflow I use Canva’s Smartmockups plugin to generate flat-lay and on-model images.

## Step 5: Publish and Pin
I upload the design to Printful and connect it to my Shopify store. When the product is live, I create a Pinterest pin using a 2:3 vertical image (1000 x 1500 pixels). The pin links directly to the product page. I write the pin description around the niche interest, not the shirt itself—for example, "minimalist border collie hiking gift for outdoor dog owners."

## The Numbers
- Time to go from idea to published listing: 30 to 45 minutes
- Monthly tool cost: roughly $20 to $40 depending on subscription tiers
- Profit per shirt after production and platform fees: typically $8 to $12
- Pinterest image ratio that performs best for apparel: 2:3 vertical

## One Honest Limitation
The trade-off is speed versus originality. AI agents produce designs quickly, but if you publish raw output without editing, your shop fills with lookalike graphics that compete on price instead of brand. I treat the agent as a junior designer: it drafts the concept, and I do the final refinement before anything goes live.

If you are building an automated earning system, start with one niche, run ten designs through this workflow, and measure which pins drive traffic before scaling to more categories.
