# AI agents tee design

# How I Use AI Agents to Design and Sell T-Shirts

I run a print-on-demand tee shop, and for the last few years I have relied on AI agents to handle the repetitive parts of design and listing. An AI agent, in my setup, is not just a chat window. It is a chain of tools that moves a tee concept from keyword to published product with minimal manual clicking.

Here is the exact workflow I use, the tools I pay for, and the one trade-off I accept.

## 1. Niche Research With an Agent Prompt Chain

Before any design work starts, I need a niche with search demand but not saturated competition. I feed a seed keyword into an LLM agent and ask it to return 20 micro-niches with estimated audience size and buyer intent.

Example output I look for:
- "vintage hiking dad hat tee"
- "minimalist coffee farmer shirt"
- "gothic library cat apparel"

I then cross-check those terms on Pinterest by searching the phrase and looking at the number of saves on the top pins. If the top pins have thousands of saves and the exact phrase appears in board titles, I treat it as a valid design direction.

## 2. Concept Generation and Slogan Writing

Once I pick a niche, I use an AI agent to generate 30 to 40 slogan and layout concepts in one batch. I prompt for:
- Typography style (bold sans-serif, hand-drawn script, distressed serif)
- Color palette (maximum three colors for screen-print friendliness)
- Central graphic idea (icon, badge, illustration, text-only)

I save the best 5 concepts to a Notion database with fields for slogan, font pairing, and color hex codes.

## 3. Image Generation

I generate the actual artwork in Midjourney or Ideogram, depending on whether the design needs clean text. Ideogram handles typography better, so I use it for slogan-heavy tees. Midjourney works better for illustrative mascots and textures.

Settings I use consistently:
- Aspect ratio: 4:5 or 1:1 for the base art
- Stylize: low to medium so the output stays printable
- No photorealistic mode; I want flat vector-style output

I generate four variations per concept and upscale the one with the cleanest lines.

## 4. Cleanup and File Prep

AI output is rarely ready for print straight from the generator. I bring the upscaled image into Adobe Illustrator (or Inkscape if I want a free option) and:
- Trace the image to vector
- Remove background artifacts
- Convert text to outlines if I added any in Photoshop
- Set the file to 300 DPI
- Export as a transparent PNG at 4500 x 5400 pixels, which is the standard size most print-on-demand platforms accept

## 5. Mockup Creation for Pinterest

For Pinterest, I need vertical pins, not square product shots. I design pins in Canva using a 1000 x 1500 pixel template.

Each pin contains:
- The tee mockup on the right third
- Large bold text on the left third repeating the slogan
- My shop logo in the bottom corner
- A brand color block that matches the tee design

I generate the mockup itself in Placeit or Smartmockups, then layer the AI-generated artwork onto the blank tee template inside Canva.

## 6. Listing Automation

When the design is final, I use an AI agent to write the product listing. I feed it the niche, slogan, and target buyer, and it returns:
- A title under 60 characters
- A 150-word description with bullet points
- 13 tags separated by commas
