# AI agents tee design

# How I Run AI Agents to Design T-Shirts for Pinterest Print-on-Demand

I used to spend an entire evening on a single t-shirt concept: sketching, revising, mocking it up, and building a Pinterest pin by hand. Now I run an agent workflow that produces five print-ready designs and their matching pins in roughly twenty minutes. I still review every output before it goes live, but the heavy lifting happens through chained AI tasks rather than manual labor.

Here is the exact system I use, the tools I pay for, and the one trade-off I accept.

## What I mean by “AI agent” in this context

I do not rely on a single chatbot prompt. I use an agent loop: one agent generates design concepts, a second agent critiques them against print specifications, and a third agent formats the final files for Pinterest and my print-on-demand provider. I trigger the loop through a no-code automation platform that watches a folder, sends prompts to an image model, and saves the results back to my design drive.

The tools in my stack are:

- **Image generation:** Midjourney or Ideogram for the base artwork (I choose based on whether I need clean typography or illustrated detail)
- **Agent orchestration:** A visual automation builder (Make or Zapier) connected to an LLM API for prompt chaining
- **Mockups:** Placeit or Canva Smartmockups for placing the design on a tee
- **Print-on-demand:** Printful or Printify for fulfillment
- **Pinterest assets:** Canva with the 2:3 vertical preset (1000 × 1500 pixels)

## My step-by-step workflow

**Step 1: Lock the niche before the agent starts.**  
I give the agent a narrow theme instead of a broad one. “Vintage-style camping tee for solo hikers” performs better than “outdoor shirt.” I also specify a color palette of no more than three ink colors to keep screen-printing and DTG costs predictable.

**Step 2: Generate five concept variations.**  
The first agent receives the niche and outputs five distinct prompts for the image model. I run them in parallel. Each prompt includes style descriptors (e.g., “flat vector, limited palette, white background, centered chest graphic”) so the art is production-ready rather than just decorative.

**Step 3: Run a print-readiness critique.**  
A second agent reviews the generated images against a checklist: minimum 300 DPI equivalent, transparent background where required, no text too close to the edge, and no copyrighted logos. It flags anything that fails. I discard the flagged images immediately rather than trying to fix them later.

**Step 4: Build the Pinterest pin.**  
I take the winning design and place it on a tee mockup using Canva. The pin canvas is always vertical—1000 × 1500 pixels. I add a short headline at the top (fewer than six words) and a small brand mark at the bottom. Pinterest favors clean vertical images with legible text, so I keep the design centered in the upper two-thirds of the pin where it displays best in the feed.

**Step 5: Export and schedule.**  
I export the pin as a PNG at 2× resolution and upload it to my Pinterest board linked to the product page. I also upload the flat design file to my print-on-demand provider so the tee listing matches the pin exactly.

## The numbers I track

I measure this workflow by three metrics:

- **Designs per hour:** 12 to 15 finished tee concepts with matching pins
- **Cost per design:** Roughly $0.40 to $0.80 in image generation and automation fees
- **Pin-to-click rate
