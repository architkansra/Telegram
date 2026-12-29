# AI agents tee design

# How I Build T-Shirt Designs with AI Agents and Sell Them Through Pinterest Pins

I run a print-on-demand t-shirt operation where AI agents handle the design production and Pinterest pins handle the traffic. I do not sketch anything by hand. I set up the agent loop once, then let it generate catalog-ready artwork while I focus on pin creative and listing optimization.

Here is the exact workflow I use, with the tools and numbers I rely on.

## 1. Niche Selection Through Pinterest Search

Before any design is generated, I validate demand on Pinterest. I type broad phrases into the Pinterest search bar—examples include "vintage hiking tee," "minimalist dog mom shirt," or "gothic bookstore aesthetic"—and study the suggested search terms that drop down. I open the top pins, note how many saves they have, and screenshot the color palettes and typography styles that repeat.

I only move forward when I see at least three recent pins in a niche with visual consistency and clear text overlay. I keep a spreadsheet with the niche name, five seed keywords, and three competitor shop names. This takes about 20 minutes per niche.

## 2. The AI Agent Loop

I run a three-agent setup to turn a niche into print-ready design concepts:

- **Agent A (Researcher):** Takes my seed keywords and outputs 20 specific t-shirt phrases or visual concepts. Example output: "Retro trail marker with coordinates," "Coffee-stained book page with serif type."
- **Agent B (Prompt Engineer):** Converts those concepts into image generation prompts. It specifies style, medium, color limits, and composition. It also adds negative prompts to avoid common print issues like low-contrast gradients or overly thin lines.
- **Agent C (Critic):** Reviews each prompt against print constraints. It flags designs with too many colors (I cap at six for screen-print-style transfers), text that wraps awkwardly around a chest print, or details that will disappear on heather gray fabric.

I run the loop until I have 50 concepts, then manually narrow them to five finalists per niche. The full cycle takes roughly 45 minutes.

## 3. Image Generation and Upscaling

I generate the artwork in an image model that handles text reliably. I use square or 4:5 aspect ratios because they translate cleanly to both product mockups and Pinterest pins.

Key settings I lock in:
- Output resolution: at least 1500 x 1500 px before upscaling
- Color mode: RGB, converted to CMYK before upload
- File format: PNG with transparent background where applicable
- Final print file: 4500 x 5400 px at 300 DPI

I upscale every finalist using a dedicated upscaler, then inspect the file at 100 percent zoom to check for blurred edges or broken letterforms. If a design fails inspection, it goes back to Agent B for a prompt revision.

## 4. Mockup Creation and Pinterest Pin Design

I do not upload raw AI images to my shop. I place each design on a apparel mockup first. I use a consistent mockup library so the shirts look cohesive across my store and pins.

For Pinterest, I build vertical pins at 1000 x 1500 px. Each pin contains:
- The mockup image filling 70 percent of the frame
- A bold text headline in the bottom third, using a font readable at mobile thumbnail size
- My shop watermark in one corner

I create three pin variations per design: one lifestyle mockup, one flat-lay, and one close-up detail shot. I write titles and descriptions using the same keywords I validated in step one, keeping descriptions under
