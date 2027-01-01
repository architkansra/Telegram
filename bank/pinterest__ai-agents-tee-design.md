# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Sell on Pinterest

I run a print-on-demand tee shop where most of my traffic comes from Pinterest design pins. I don’t illustrate every shirt by hand. I use AI agents to generate the concepts, then I clean them up and list them. Here is the exact process I follow.

## What I mean by AI agents

I don’t just type one prompt into an image generator and hope for the best. I chain tools together. A large language model writes design briefs, an image generator makes the art, an upscaler fixes resolution, and a mockup tool places it on a shirt. The human part is choosing the niche and approving the final file.

## My step-by-step workflow

**1. Pick a micro-niche**  
I search Pinterest for broad terms like “funny t-shirt” or “minimalist tee,” then look at the suggested tags underneath. I write down three to five specific audiences, such as night-shift nurses, backyard beekeepers, or people who hate Mondays. A narrow audience beats a generic one every time.

**2. Generate design briefs with an LLM**  
I ask an LLM to write ten design briefs for that niche. Each brief includes subject, style, color palette, and composition.  
Example brief: “A distressed retro sunset silhouette of a coffee cup with steam forming the words ‘Espresso Yourself,’ cream and burnt orange palette, white background, flat vector style.”

**3. Create the artwork**  
I run the briefs through Midjourney or Ideogram. I set the aspect ratio to 4:5 because vertical images perform better on Pinterest. I generate four variations per brief and keep the one with the cleanest lines and the most legible text.

**4. Remove the background**  
I upload the chosen image to remove.bg or use Photoshop’s select-and-mask tool. The goal is a transparent PNG with no white box around the art.

**5. Size for print**  
Print-on-demand vendors usually require 4500 x 5400 pixels at 300 DPI. If the AI output is too small, I run it through Vectorizer.ai to convert it to a vector, then export at the required dimensions.

**6. Build the mockup**  
I place the design on a blank tee mockup in Canva or Placeit. I prefer heather-gray or cream shirts because they make colorful designs pop without competing with the background.

**7. Create the Pinterest pin**  
I design a vertical pin at 1000 x 1500 pixels. The top third shows the mockup, the middle third has a short benefit line in bold sans-serif text, and the bottom third carries my shop name. I link the pin directly to the product page.

## Tools and costs I actually use

- LLM for briefs: $20 per month  
- Midjourney: $10 per month for the basic plan  
- remove.bg: free for low-res, about $0.25 per high-res image  
- Vectorizer.ai: around $9 per month  
- Canva Pro: $12.99 per month  
- Print-on-demand provider: no upfront fee; they take a cut of each sale

My typical tee lists for $24 to $28. After the base garment cost and platform fees, I keep roughly $6 to $9 per shirt. Volume matters more than margin on a single design.

## The honest limitation

AI still struggles with readable text on apparel. I often have to retype the words in Canva or Illustrator because the image generator misspells them or warps the letters. That manual cleanup is the trade-off
