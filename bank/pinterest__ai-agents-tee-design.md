# AI agents tee design

# How I Use AI Agents to Design T-Shirts (and What Actually Works)

I've been building a tee design workflow around AI agents for over a year now, and I want to walk you through exactly how it works — the tools, the prompts, the bottlenecks, and the one thing that still breaks every single time I try to automate it.

## The Setup That Matters

I'm not doing full "type a prompt and print a shirt" automation. That produces garbage. What I do instead is build a pipeline where an AI agent handles the ideation, prompt engineering, and iteration cycle while I stay in the loop for curation and final output.

Here are the tools in my stack:

- **GPT-4 or Claude** for concept generation and prompt refinement
- **Midjourney** (v6) or **Ideogram** for image generation, depending on the design style
- **Recraft** for vector-style graphics and text-heavy designs where clean edges matter
- **Photopea** or **Affinity Photo** for final cleanup and print-ready file preparation
- **Placeit** for mockups

The agent layer — the thing that connects these tools and iterates — is where I use a custom GPT with a system prompt, or in more advanced setups, a Python script that chains API calls between an LLM and an image generation endpoint.

## The Workflow, Step by Step

### Step 1: Concept Generation

I feed my agent a brief. Not a vague one. Something like:

> "Generate 10 t-shirt design concepts targeting left-handed musicians who also love hiking. Style: retro screen-print aesthetic. Color palette: muted earth tones with one accent color. No text in 5 of the 10, text-based in the other 5."

The agent returns concepts like:

- A lefty guitar pick shaped like a mountain peak
- A campfire scene where the marshmallow roast is happening but the guitarist is playing one-handed
- A topographic map where the contour lines form the shape of a guitar neck

This step alone saves me 2-3 hours per design batch. I used to sit there brainstorming niches and angles. Now the agent gives me 30-50 concepts in minutes and I pick the 5-8 that feel commercially viable.

### Step 2: Prompt Engineering for Image Generation

This is where the agent earns its keep. Raw concepts are not good Midjourney prompts. My agent takes a selected concept and translates it into a generation prompt with the right structure:

```
Retro screen print illustration of a guitar pick shaped like a mountain summit, 
limited color palette: olive green, burnt sienna, cream, with a single coral accent. 
Thick outlines, halftone texture overlay, flat design, no gradients. 
White background, centered composition, t-shirt graphic style --ar 4:5 --s 250
```

The agent iterates on this. If I tell it "the composition feels too busy," it rewrites the prompt to simplify — removes secondary elements, tightens the focal point, adjusts the style weight. I've watched it go through 6-8 revisions on a single prompt, and the improvement curve is real.

### Step 3: Generation and Selection

I generate in batches. For Midjourney, that's 4 images per prompt. I feed the best ones back to the agent for self-critique:

- Are the edges clean enough for screen printing?
- Is there unwanted detail that would muddy at 300 DPI?
- Does the negative space work for placement on a chest or back print?

The agent flags issues. I make the final call.

### Step 4: Print-Ready Output

Once I've selected a design, I run it through cleanup:

1. Upscale to 4500x5400px minimum (18x18 inches at 300 DPI for a large front print)
2. Isolate the design from background
3. Convert to the right color mode — spot colors if doing screen print, CMYK for DTG
4. Check for minimum line weights (nothing thinner than 1pt)

This is where Recraft shines over Midjourney for me. Its vector output gives me cleaner edges and actual scalable files. Midjourney gives me beautiful raster images that need more manual work.

## What the Agent Still Can't Do

**Text rendering.** Every single time. AI image generators still butcher typography. If my design needs "LEFTY FOR LIFE" in a specific font across the chest, the AI will misspell it, distort the letterforms, or generate uncanny pseudo-text.

My workaround: I generate the graphic element only, then add text manually in Affinity Photo using fonts I own. The agent can suggest font pairings and layout hierarchy, but the actual text is always mine.

This limitation kills full automation for maybe 40% of my designs, since text-based tees are a huge segment of what sells.

## The Numbers

For context on throughput:

- **Before the agent workflow:** 3-5 designs per day, including research and iteration
- **After:** 10-15 designs per day for graphic-only tees, 6-8 if text is involved
- **Rejection rate:** About 60% of what I generate never makes it to a product listing. The agent helps me get to a viable candidate faster, but I'm still curating hard.

My cost per design (API calls + generation credits) runs about $0.80-1.50. Not nothing, but cheaper than my time at any reasonable hourly rate.

## The Honest Trade-Off

Speed and volume went up. But the designs have a recognizable "AI texture" to them — a certain over-polished, slightly soulless quality that buyers can sometimes feel even if they can't articulate it. The designs that perform best are the ones where I've intervened heavily: tweaked the composition, added hand-drawn imperfections, chosen a more specific aesthetic direction than the agent would default to.

If you let the agent run fully autonomous, you get generic. The human eye in the loop isn't optional. It's the thing that separates your store from the thousand other stores running the same prompts.

## Getting Started

If you want to try this:

1. Pick one niche. One. "Funny cats" is dead. "Australian cattle station managers who fish" is a niche.
2. Write a 200-word system prompt that defines your aesthetic constraints, color philosophy, and output format.
3. Use a custom GPT or API chain to generate concepts, then refine prompts for your image tool of choice.
4. Generate in batches of 20. Select ruthlessly.
5. Always add text manually. Always.

The workflow isn't magic. It's a force multiplier for someone who already understands design principles and knows what sells. If you don't have taste yet, the agent will amplify your bad taste at scale, and that's a waste of API credits.
