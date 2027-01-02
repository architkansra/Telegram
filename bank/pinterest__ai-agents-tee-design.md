# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I've been building a workflow with AI agents for t-shirt design for over a year now, and I want to walk you through exactly how it works — the tools, the prompts, the bottlenecks, and the one thing that still trips me up every single time.

## The Core Setup

I run three agents in sequence. Each one has a specific job, and I don't let them overlap. The moment I tried to make a single agent "do everything," output quality dropped hard.

**Agent 1: The Niche Scout.** This one takes a broad product category — say, "gardening humor" — and surfaces 15 to 20 specific design angles. Not generic stuff like "cool gardening shirt." I mean specific, buyable concepts like "wilted plant empathy" or "compost turning metaphor for therapy." I feed it a system prompt that includes actual bestseller patterns from Merch by Amazon and Etsy. It scrapes titles and tags, looks for repeated structural patterns, and spits out angles ranked by specificity.

**Agent 2: The Prompt Architect.** This is where things get real. Agent 1's output goes into Agent 2, which translates each design concept into an image-generation prompt tuned for a specific AI image model — I primarily use Midjourney, but I've tested Stable Diffusion XL and DALL-E 3 for certain styles. Agent 2 doesn't just write "a funny cactus." It structures prompts with explicit art-style tags, composition notes, color palette constraints, and — critically — it bakes in instructions to avoid text rendering in the image, because AI-generated text on shirts is almost always garbage. I want clean illustrations I can overlay type on myself.

**Agent 3: The QA Filter.** This is a text-only agent. It takes the final image filenames and my design descriptions and checks them against a checklist: Does the concept avoid trademarked phrases? Is the visual metaphor clear at thumbnail size? Will the print file need more than three colors for screen printing? It's not creative — it's a gatekeeper. I set it up with a knowledge base of USPTO trademark databases and common rejection criteria from print-on-demand platforms.

## The Actual Design Workflow, Step by Step

Here's what a single design cycle looks like on my end:

1. I pick a niche and run it through Agent 1. Takes about 90 seconds. I get back a ranked list.
2. I manually pick the 3 to 5 angles that make me react with an actual "yeah, someone would buy that" gut check. This step is not optional. The agents don't have taste. I do.
3. Agent 2 generates 3 prompt variations per concept. So 9 to 15 prompts. I tweak a few by hand — usually adjusting art style references or simplifying compositions.
4. I batch-generate in Midjourney using those prompts. Each batch is 4 images. I'm looking at roughly 36 to 60 raw outputs.
5. I cull hard. Maybe 6 to 8 images survive. I upscale the keepers to 4500px at 300 DPI using Topaz Gigapixel AI.
6. I open the upscaled files in Procreate on my iPad and add typography. This is where I spend the most time per design — usually 20 to 30 minutes per shirt for type placement, kerning, and layout.
7. Agent 3 reviews everything before upload. Flags anything risky.

A full batch of 5 designs takes me about 3 to 4 hours end to end. Before I had this agent pipeline, the same batch took closer to 8 or 9 hours, mostly because I was burning time on ideation and prompt trial-and-error.

## The Art Styles That Actually Work

After hundreds of generations, I've found that certain aesthetic directions produce far more usable results than others:

- **Line art and single-weight ink illustrations.** These upscale cleanly, print well in one color, and the AI handles them with high consistency. Retro botanical, minimal animal outlines, simple geometric patterns — all reliable.
- **Vintage distressed typography with illustrative elements.** I generate the illustration with AI, then handle the distressed type and texture overlays manually. Trying to get AI to produce convincing vintage lettering is a waste of generations.
- **Flat-color vector-style graphics.** Bold shapes, limited palettes. These work especially well for niche humor designs where the image needs to read instantly at small sizes.

What doesn't work well: photorealistic renders (uncanny valley on shirts), watercolor styles (bleed issues in print), and anything with fine text baked into the image.

## The Honest Limitation

AI agents are excellent at volume and variation, but they are genuinely bad at cultural timing and taste calibration. I've had Agent 1 suggest design angles that were technically clever but completely flat because the reference point was stale. I've had Agent 2 generate prompts that produced beautiful images with zero commercial instinct — technically impressive compositions that nobody would wear because they looked like art prints, not apparel.

The irony detection, the visual punch, the "this is the kind of thing someone tags their friend in" factor — that still requires me. The agents handle the grind. They don't handle the judgment. If I try to fully automate the selection step, my conversion rate drops by what feels like half.

## File Prep and Print Specs I Stick To

Every design I upload goes through the same technical pipeline:

- **Canvas:** 4500 x 5400px, 300 DPI, transparent PNG
- **Color mode:** RGB for print-on-demand, CMYK conversion if I'm doing local screen printing
- **Minimum color separation:** 3 colors for DTG printing, unlimited for POD but I keep it under 6 for cost efficiency
- **Text legibility check:** I shrink the design to 2 inches wide on screen. If the text is unreadable, it goes back to Procreate.

I use a template PSD with safe-area guides so the design never bleeds into the shirt seam zones. Standard placement: 2 inches below the collar for center chest, or 1 inch below the shoulder seam for pocket prints.

## What I'd Tell Someone Starting Today

Build the agents one at a time. Get Agent 1 producing useful angles before you touch Agent 2. Get Agent 2 generating clean, text-free illustrations before you worry about Agent 3. Each agent needs its own iteration cycle.

And resist the urge to skip the manual typography step. The shirts that perform best — the ones that get repeat buyers — are the ones where the type choice and layout feel intentional. AI can give you the illustration. The words and how they sit on the shirt? That's still a human job, and honestly it's the part I enjoy most.
