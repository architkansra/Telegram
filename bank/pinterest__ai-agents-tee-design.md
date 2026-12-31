# AI agents tee design

# AI Agents for T-Shirt Design: My Workflow and Honest Results

I've been designing tees for print-on-demand for a few years now, and the shift to AI agents changed how I handle the boring parts—mockup variations, colorway testing, and keyword research for listings. The actual art still needs a human eye, but agents handle the grind around it.

## What I Mean by "AI Agents" Here

Not a single image generator. An agent in my setup is a small chained workflow: one step generates a concept prompt, another generates the image, a third checks it against my brand rules (no text errors, no copyright-adjacent faces, readable at small size), and a fourth writes listing copy. Each step feeds the next. I run mine in a simple Python script with OpenAI's API for text and a local ComfyUI instance for images. Total cost per finished design averages around $0.40 in API calls, versus $15–$25 I used to pay a freelance designer for rough drafts.

## My Actual Workflow

1. **Brief input.** I type a one-line niche, e.g. "retro camping, pine trees, muted earth tones, 3-color print."
2. **Prompt expansion.** The agent expands this into four detailed prompts with style tags, then a critique prompt checks for printability—bold shapes, limited colors, no fine gradients.
3. **Image generation.** Four images at 2048×2048 PNG.
4. **Auto-filter.** A vision step rejects anything with text artifacts or faces that could read as a real person. Usually one or two survive.
5. **Mockup render.** Surviving designs get composited onto three tee colors (black, oatmeal, heather grey) at two angles.
6. **Listing copy.** Final step writes title, tags, and description tuned to my shop's tone.

End to end: about 12 minutes per design set. Manual version took me roughly an hour.

## What Actually Worked

The biggest win was colorway testing. I used to guess. Now I generate a design once and render it on eight garment colors in about 30 seconds. My best-selling mockup—oatmeal with a 3-color pine illustration—only existed because the agent rendered it; I'd never have tried that colorway on my own.

The second win was consistency. My earlier designs had wildly different illustration styles because I was hiring different freelancers. The agent keeps a style anchor prompt I defined once, so my shop looks like one brand.

## The Trade-Off I Won't Sugarcoat

Agent-generated art still looks slightly "AI" to trained eyes—over-smooth gradients, perfect symmetry, that faintly plastic texture. My fix is a manual 10-minute pass in Photoshop: add grain, break symmetry slightly, push one color a bit off. Designs I skip this step on underperform in clicks. So the honest truth is the agent saves me time upstream but costs me a finishing tax downstream. If you hate manual touch-ups, this workflow will frustrate you.

## Tools I Actually Use

- ComfyUI with a custom SDXL checkpoint trained on my own past designs (about 40 images, trained for 30 minutes on a 4090)
- OpenAI API for prompt expansion and listing copy
- A simple Pillow script for mockup compositing
- My own brand-rules text file that the agent references on every run

## One Rule I'd Give Anyone Starting

Write your brand rules as a plain text document before touching any tool. Font preferences, banned imagery, color palette, print constraints. The agent is only as consistent as the rules you hand it, and vague rules produce vague designs. Mine is about 600 words and lives in the same repo as the script.

That's it. Not magic, not a replacement for taste—just a faster way to get from idea to sellable mockup.
