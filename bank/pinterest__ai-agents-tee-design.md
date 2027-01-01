# AI agents tee design

# AI Agents for T-Shirt Design: My Pinterest-to-Print Workflow

I run a print-on-demand tee shop where the designs come from AI agents and the traffic comes from Pinterest design pins. I do not draw, and I do not hold inventory. The system generates the artwork, formats the pin, and pushes the listing to my storefront while I sleep.

## The Stack I Use

- **Image generation:** Midjourney for illustration style, Ideogram when the design needs readable text, and DALL-E 3 for rough concept variations.
- **Upscaling:** Topaz Gigapixel AI to push files to 4500 × 5400 pixels at 300 DPI, which is the baseline most print providers require.
- **Design layout:** Canva with a saved 1000 × 1500 px pin template (2:3 aspect ratio) that includes a bold title bar and a small mockup of the tee.
- **Print fulfillment:** Printify, connected to a Shopify store.
- **Automation glue:** Make (formerly Integromat) watches a Google Drive folder. When I move an approved design into the "ready" folder, it triggers the product creation and pins the image to Pinterest.

## My Step-by-Step Process

**1. Pick a narrow niche.**  
I avoid broad categories like "funny t-shirts." Instead, I target micro-niches such as "left-handed guitar players," "highland cattle owners," or "night-shift ICU nurses." I validate demand by searching Pinterest and Etsy for the exact phrase and checking how many repins or sales similar listings have. If I see fewer than a dozen relevant pins, I skip it.

**2. Generate the artwork.**  
I run 20 to 30 prompt variations per niche. A typical prompt looks like:

> Minimalist vector illustration of a highland cow wearing glasses, flat colors, white background, no text, no shading, suitable for t-shirt print --ar 4:5 --v 6

I select the strongest three, upscale them, and remove the background using Canva’s background remover or Photoshop.

**3. Let the AI agent write the listing.**  
I use a custom agent built with CrewAI that receives the final image file and outputs:
- A product title under 60 characters
- 13 Etsy tags
- A 300-word description focused on gift occasions
- A Pinterest pin title and description

The agent pulls from a keyword spreadsheet I maintain, so it does not invent random tags. It repeats the same high-intent phrases buyers actually search.

**4. Build the Pinterest design pin.**  
Inside Canva, I place the tee mockup on the left third of the 1000 × 1500 canvas and the agent-written title on the right third in a heavy sans-serif font. I use one brand color across all pins so the profile looks cohesive. I export as a PNG at 2x resolution.

**5. Publish and syndicate.**  
I upload the design to Printify, set a retail price roughly 2.5× the base cost, and push it to Shopify. Simultaneously, I schedule the pin to a relevant Pinterest board using Tailwind. The pin links directly to the product page, not a blog post.

## What the Numbers Look Like

From my own account, a single design typically costs me $0.04 to $0.12 in image generation credits and about eight minutes of hands-on time from prompt to live listing. A well-targeted pin can generate between 50 and 300 outbound clicks in its first three months, with a conversion rate around 1.5% to 3
