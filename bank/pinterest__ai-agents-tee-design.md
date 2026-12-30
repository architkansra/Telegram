# AI agents tee design

# I Use AI Agents to Design T-Shirts in Under an Hour: My Workflow

I have a small print-on-demand shop with about sixty designs live across two platforms. About two-thirds of them came from a workflow I built around AI agents last year, and the rest from manual design. The agent-driven ones sell at roughly the same rate, but they take me a quarter of the time.

Here is the exact process I use.

## The stack

- An agent framework (I use a Python-based one with tool calling, but anything with function calling works)
- Image generation API (Midjourney via a Discord bot wrapper, or an open model hosted on Replicate)
- A vectorizer (Vector Magic or Recraft's vector endpoint)
- Mockup generator (Placeit or a local template set)
- Naming/checklist agent (just an LLM with a structured prompt)

## Step 1: Brief the agent with constraints, not vibes

Vague prompts waste generations. I give the agent a structured brief: niche, target audience, color count limit (max 4 for DTG), style keywords, and a negative list. Example brief: "retro camping, outdoorsy adults 25-40, max 4 colors, no text, bold shapes, avoid photorealism."

The agent expands this into five distinct concept prompts, each with a different composition angle (hero object, scene, typography-led, pattern, mascot).

## Step 2: Generate and rank

I run all five through the image model at 1024x1024, then the agent scores each on three criteria I defined: contrast at thumbnail size, color count compliance, and niche fit. It returns a ranked list with one sentence of reasoning per image. I keep the top two.

## Step 3: Vectorize and clean

PNGs go through the vectorizer. I manually check for stray artifacts and merge overlapping paths. This step takes about ten minutes per design and is the one place I do not fully automate, because auto-trace artifacts print poorly on dark shirts.

## Step 4: Mockup and listing

The agent generates mockup filenames, alt text, and a product description using my template. I review and upload.

## Honest limitation

Agent-generated designs can drift generic. Without strong constraints and a human review at vectorizing, you end up with forgettable art that blends into every other AI shop. The ten minutes of manual cleanup is what keeps mine distinct.
