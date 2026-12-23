# AI agents tee design

# How I Design T-Shirts With AI Agents (And Where It Actually Breaks)

I run a small print-on-demand shop, and about half my catalog comes from a workflow I built around AI agents. Not chatbots you prompt once — actual agents that chain steps together: concept → prompt refinement → image generation → upscaling → cleanup → listing copy. This post is the honest version of that workflow, including the part that wastes my time.

## The agent pipeline

I use a simple orchestrator. Each agent has one job and hands off to the next via a shared folder structure (one folder per design, named with a slug like `retro-cat-astronaut-01`).

**Agent 1 — Concept generator.** I feed it a niche (e.g., "outdoor dads who like puns") and a target aesthetic. It returns 20 short concept blurbs. I pick 3–4. The key detail: I require it to output *both* a visual description and a one-line joke/pun, because the joke drives the caption and the visual drives the image prompt. Skipping the joke step produces nice-looking shirts nobody buys.

**Agent 2 — Prompt engineer.** Takes the chosen concept and writes a Midjourney/DALL·E-style prompt with explicit technical constraints: "vector flat illustration, 3 colors max, transparent background, centered, no text artifacts." I added "no text artifacts" after losing three designs to garbled letters in the middle of the art.

**Agent 3 — Image generator.** Runs the prompt, returns 4 variations. I manually pick one. (I tried automating the pick with a CLIP-based scorer; it picked the same flat, high-contrast image every time and my catalog started looking identical. Manual pick stays.)

**Agent 4 — Upscaler + cleanup.** Upscales to 4500px on the long edge (DTG print standard for my printer), then a quick pass in Photopea to remove stray pixels and confirm transparency.

**Agent 5 — Listing copy.** Writes title, 5 bullet tags, and a 40-word description. I edit heavily here.

## Where it breaks

The honesty section: agents are bad at *novelty*. If I ask for "a cat doing yoga," I get a generic cat doing yoga. The agent doesn't know what makes a design *sell* — the specific absurdity, the inside joke, the visual pun that makes someone stop scrolling. My best-selling design ("a possum holding a tiny coffee cup with the text 'not today'") came from me, not the agent. The agent's version of that concept was a possum with a regular coffee mug and no text. Technically fine. Emotionally flat.

So my real workflow: agents handle volume and the boring parts (prompts, upscaling, listings), I handle the 10% that makes it art. A design that takes me 4 hours manually takes 35 minutes with this pipeline, but the 35 minutes includes me rewriting the concept and the final prompt.

## Numbers that matter

- 20 concepts → 4 selected → 1 final design per session
- ~35 minutes per finished design (was 4 hours)
- Print file: 4500px, 300 DPI, sRGB, transparent PNG
- Tags: exactly 5 per listing (my printer's platform weights the first 3)

## Trade-off I live with

Volume vs. soul. The agent pipeline lets me publish 12 designs a week. Before, I published 3. Revenue per design is lower because fewer are hits, but total revenue is up. I accept that most of these designs are "fine" rather than "great." If I wanted only great, I'd drop the agent and do 3 a week by hand. I haven't, because the math favors volume — but I keep one hand-designed "flagship" release per month to stay sharp.

## Setup notes

- Folder-per-design naming convention keeps agents from overwriting each other's outputs
- I version prompts in a plain text file inside each folder (prompt_v1.txt, prompt_v2.txt) — agents revise a lot
- Never let the listing agent write my brand voice; it defaults to "perfect for any occasion" and that phrase has never sold me a shirt

That's the whole thing. If you try it, the possum test: if your agent can't generate something you'd actually wear, you're prompting too generically.
