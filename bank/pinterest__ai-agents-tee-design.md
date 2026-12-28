# AI agents tee design

# My AI Agent T-Shirt Design Workflow

I started using AI agents to handle the repetitive side of my t-shirt design business after I realized I was spending more time resizing images and uploading mockups than actually creating graphics. The system I built runs the design pipeline from concept to print-ready file without me touching every step manually.

## The tools I use

- **Midjourney v6** for base illustration generation
- **Ideogram** when the design needs readable typography
- **Remove.bg** or Photoshop for background isolation
- **Upscayl** for upscaling to print resolution
- **Canva** for mockup composition
- **Printful** or **Printify** for fulfillment and store connection

My target output is a PNG file at 4500 x 5400 pixels, 300 DPI, with a transparent background and a file size under 25 MB. That is the sweet spot for most print-on-demand platforms.

## How the agent fits into the process

I set up the agent to manage the loop between idea and production. Here is the sequence:

1. **Niche input.** I give the agent a category, such as "vintage hiking patches" or "minimalist line art for coffee lovers."
2. **Prompt generation.** The agent writes five distinct image prompts based on style references I saved earlier. It specifies aspect ratios, color palettes, and excluded keywords to avoid trademarked terms.
3. **Batch generation.** The agent sends the prompts to the image generator and collects the outputs.
4. **Selection and cleanup.** I review the grid, pick the strongest three, and run them through background removal and upscaling.
5. **Mockup creation.** The agent places the final graphics onto blank tee templates in Canva and exports front-and-back preview images.
6. **Listing draft.** It writes a title and tags using the niche keywords, then pushes the design to my print-on-demand partner.

I usually produce 20 to 30 designs per niche before deciding whether to scale that theme or move to a new one.

## One honest limitation

AI image generators still struggle with consistent text placement and small details. If a design relies on a specific slogan or intricate hand-drawn element, I often have to redraw that portion manually or generate twenty versions before one is usable. The agent speeds up volume, but it does not remove the need for a human quality check before a design goes live.

## What makes this sustainable

The workflow works because it separates idea generation from execution. I spend my time on curation and niche research, while the agent handles the production steps that used to eat up my afternoons. As long as I keep the print specifications fixed and review the final output, the system runs the same way regardless of when I use it.
