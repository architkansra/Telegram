# AI agents tee design

# How I Use AI Agents to Design Tees That Actually Sell

I've been running a small print-on-demand shop for three years now, and for the first two of them I designed every shirt by hand in Illustrator. About eight months ago I started experimenting with AI agents to handle the ideation-to-mockup pipeline, and it cut my design time from roughly four hours per listing to about forty minutes. This post is the exact workflow I use today, including the parts that still annoy me.

## What "AI agents" means in this context

I'm not talking about a single prompt that spits out a finished design. An agent here is a small chain of specialized steps: one component researches trending niches, another generates concepts, a third refines a chosen concept into a print-ready graphic, and a fourth checks it against my brand rules. I built mine on top of a simple orchestration layer that passes outputs between steps. You could do the same thing with Zapier, Make, or a short Python script.

## My four-step workflow

**Step 1 — Niche research (about 5 minutes).** I feed the agent a seed keyword like "cat lady" or "retro gaming" and have it pull autocomplete suggestions, forum thread titles, and search volume estimates. It returns a ranked list of 15-20 micro-niches. I pick three.

**Step 2 — Concept generation (about 10 minutes).** For each micro-niche I ask the agent to generate 20 design concepts with a specified style (vintage, minimalist, kawaii, etc.). It outputs short descriptions plus suggested text overlays. I usually discard 17-18 of them. The remaining two or three get flagged for generation.

**Step 3 — Image generation and cleanup (about 15 minutes).** I use the agent to generate the actual artwork, then run it through a background-removal tool and upscale to at least 4000×4000 pixels at 300 DPI. This is the step where most people stop and regret it later, because a 1024×1024 PNG looks fine on screen and terrible on a printed shirt.

**Step 4 — Brand check and mockup (about 10 minutes).** The agent verifies the design against my checklist: readable text at small sizes, no trademarked phrases, color count under 6 for screen-print compatibility, and contrast ratio above 4.5:1. Then it composites the design onto my standard mockup templates and writes the listing copy.

## The tools I actually use

- A language model with vision capability for the agent logic
- A diffusion-based image generator for artwork
- A background remover (I use remove.bg's API)
- An upscaler (Topaz Gigapixel or the open-source Real-ESRGAN)
- Canva or Photoshop for final mockups
- My shop platform's bulk upload CSV

Total monthly tool cost lands around $47. One good-selling design pays for two months.

## The honest limitation

AI agents are genuinely bad at typography. They can generate beautiful illustrations, but if I let the agent typeset the slogan itself, I get kerning that's off by a pixel, weird letter weights, and occasionally a letter that's actually a different character wearing a costume. I now generate all text overlays manually in Illustrator or Canva and only let the agent handle the illustrative elements. Expect to spend 5-10 minutes per design fixing type by hand.

## A few things that took me months to learn

- Generate designs at 1:1 aspect ratio even for horizontal layouts. Cropping is easier than regenerating.
- Keep a "do not generate" list of phrases and brand names that you paste into every prompt. Trademark mistakes are expensive.
- Save your successful prompts in a spreadsheet with the resulting design's sales numbers. After 30 designs you'll see patterns.
- Always order one physical sample before listing. Color shifts between screen and fabric are real, and AI-generated reds shift more than other colors in my experience.

## What to expect in the first 30 days

If you're starting from zero, expect to publish 20-30 listings in your first month while the workflow feels clunky. Sales will be slow for the first 60-90 days on most platforms. The agent doesn't fix that; it just lets you test more ideas in the same amount of time.

That's the whole system. Nothing here requires coding experience, though a little scripting helps. The biggest lever is volume plus consistent brand identity, and the agent is what makes the volume possible without burning out.
