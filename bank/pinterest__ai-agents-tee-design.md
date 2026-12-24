# AI agents tee design

# How I Use AI Agents to Design T-Shirts (Workflow, Tools, and Real Costs)

I design and sell printed tees on demand, and about eight months ago I stopped treating image generators as single-shot magic boxes. The shift that actually changed my output was moving to agents — pipelines where one model plans, another generates, and a third checks. This post walks through the exact setup I run, what it costs me per design, and where it still breaks.

## What an "Agent" Means Here (Not Just a Prompt)

A plain prompt to an image model gives you one result and hopes for the best. An agent setup chains steps: a language model writes the brief, an image model produces variants, a vision model critiques them against the brief, and the loop repeats until something passes. The difference in quality isn't subtle. My rejection rate dropped from roughly seven out of ten designs to about two out of ten.

## My Stack

- **Brief writer:** Claude (Sonnet) — I feed it a niche, audience, and mood, and it returns a structured spec: subject, composition, palette, typography, and constraints.
- **Image generation:** Midjourney v6 for illustrated/graphic tees, DALL·E 3 for text-heavy designs where I need legible lettering.
- **Critique loop:** GPT-4o Vision with a scoring rubric I wrote myself (printability, contrast, originality, trend-fit on a 1–5 scale).
- **Upscaling:** Topaz Gigapixel for anything going to a print-on-demand supplier at 4500×5400 px.
- **Automation glue:** n8n running locally on a Mac mini. Total orchestration cost: about $14/month for API calls at my volume.

## The Workflow Step by Step

**1. Brief generation.** I prompt Claude with something like: *"Audience: women 25–40 who hike. Niche: trail culture. Mood: calm, earthy. Give me 5 tee concepts with subject, composition, palette (hex codes), and typography style."* It returns five specs. I pick two.

**2. Generation.** I paste each spec into Midjourney with the `--ar 4:5` flag (tee canvas ratio) and `--style raw` to reduce over-stylization. I generate 8 variants per concept.

**3. Critique.** I send all 16 images plus the original spec to GPT-4o Vision with my rubric. It returns scores and one-sentence notes. Anything averaging below 3.5 gets discarded automatically by n8n.

**4. Regeneration on failures.** For the survivors that scored 3.5–4.0, the agent rewrites the prompt incorporating the critique notes and regenerates 4 more variants. This is where the magic is — the critique is specific ("subject too small, needs 30% more negative space, palette too saturated for print").

**5. Human gate.** I review the final set. This takes me about 12 minutes per batch of two concepts. I pick the winner, upscale, and upload to my supplier.

## Real Numbers

- Time per finished design: ~45 minutes, down from ~2.5 hours.
- Cost per finished design: ~$0.90 in API calls (Midjourney subscription amortized, plus OpenAI and Anthropic usage).
- Sell-through: my agent-assisted designs convert roughly 1.6× better than my old manual ones, though I'll be honest that my sample is small and the comparison isn't perfectly controlled.

## The Honest Limitation

Here's the trade-off nobody mentions: agents optimize for what you measure. My rubric rewards printability and contrast, so my designs trend toward safe, high-contrast compositions. The weird, risky, memorable tees — the ones that sometimes go viral — don't score well on my rubric, so the agent kills them. I now keep a "wildcard" slot where I skip the critique loop entirely and just ship one raw Midjourney favorite per week. That single change brought back the personality my catalog was losing.

## Three Tips If You Try This

1. **Write your rubric before you generate anything.** Vague critique prompts produce vague feedback. Score on concrete axes.
2. **Keep the human gate.** Agents are great at iteration, terrible at taste. Never let one auto-publish to a store.
3. **Version your prompts.** I store every brief and prompt in Notion. When a design sells well, I trace back exactly what produced it.

## Closing

The agent isn't a designer. It's a tireless junior with strong pattern-matching and no aesthetic judgment. Treat it that way — give it specs, let it iterate, and keep the final call for yourself — and it'll pay for itself in the first week.
