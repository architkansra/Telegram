# AI agents tee design

# How I Use AI Agents to Design T-Shirts

I run a print-on-demand tee shop where every design starts with an AI agent and ends as a Pinterest pin. I do not sketch by hand, and I do not hire freelance artists for every niche. Instead, I orchestrate a small stack of tools that generates artwork, writes listing copy, and prepares images for Pinterest—all without me touching each file individually.

Here is the exact system I use.

## Step 1: Generate the base artwork

I start in Midjourney or Ideogram with a prompt built around a specific niche keyword, such as "retro camping" or "minimalist architecture." I keep the prompt constrained so the output stays printable:

- Aspect ratio: 3:4
- Stylize: low
- Background: solid white or transparent
- Color limit: no more than six distinct colors

I upscale the selected image to 4500 x 5400 pixels at 300 DPI, which is the standard file size most print providers accept for direct-to-garment printing. If the background is not transparent, I run it through remove.bg or Photoshop to isolate the graphic. I save the final PNG in sRGB color mode.

## Step 2: Let the agent handle the repeatable work

I connect an AI agent to my print provider using Make.com (n8n works too). The agent receives a niche keyword, generates ten design concepts through the image API, and writes three listing titles and ten tags for each concept. I review the output in a spreadsheet before anything goes live.

For each niche, I set the agent to produce:

- 20 design variations
- 5 mockup images on different shirt colors
- 1 product description under 150 words

The agent pushes the approved files to Printify, where I set a base price of $24.99 for a standard cotton tee. My target profit after production and platform fees is roughly $8 per shirt.

## Step 3: Build the Pinterest pin

I open Canva and use a vertical template at 1000 x 1500 pixels (2:3 ratio). I place the tee mockup on the right third of the pin and leave the left two-thirds for a clean title overlay. I use one bold sans-serif font, no more than two colors, and I never crowd the image with text.

The pin title stays under 100 characters. The description includes two or three keywords related to the niche and a direct link to the product page. I schedule the pin to a board dedicated to that niche, and I repeat the process for every new design batch the agent produces.

## The honest limitation

AI agents are excellent at volume, but they are weak at text inside images. If a design includes a slogan or typography, the agent often misspells words or warps the lettering. I always check the final mockup zoomed in at 100 percent before publishing, and I fix any text errors manually in Canva or Illustrator. That manual check is the one step I cannot fully automate without risking a listing with a typo.

This setup keeps my tee catalog full and my Pinterest boards active without me designing every shirt from scratch.
