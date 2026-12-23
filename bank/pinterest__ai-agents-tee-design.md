# AI agents tee design

# How I Design T-Shirts With AI Agents Without Burning Hours

I spent three weeks last month generating shirt graphics the old way — one prompt, one image, one disappointment at a time. Then I built a small pipeline of three AI agents and cut my design time from two hours per shirt to about twelve minutes. Here is the exact setup I use, what it costs, and where it still falls apart.

## The Three-Agent Pipeline

I run a sequential chain. No fancy orchestration framework. Just three prompt templates passed hand to hand like a baton.

**Agent 1 — Concept & Copy.** I give it a niche phrase (say, "cat dad") and ask for ten shirt concepts, each with a main graphic idea, a secondary accent, and a short text string under eight words. I force it to output JSON. This matters because Agent 2 and Agent 3 parse that JSON directly, and free-form prose breaks the chain every time.

**Agent 2 — Image Generation.** I feed it the concept JSON and have it expand each idea into a detailed image prompt with style modifiers (flat illustration, bold outline, limited palette of four colors max). I cap the palette because print-on-demand vendors charge more for complex prints, and buyers cannot tell the difference at arm's length. Agent 2 outputs one prompt per concept.

**Agent 3 — Mockup & Listing.** This one takes the generated image URLs, selects a shirt color, writes a title, a 150-character description, and five tags. I also make it generate a second prompt for a "lifestyle" mockup scene (person wearing the shirt in a coffee shop, etc.).

## Tools and Cost

- **Concept & copy agent:** Claude, $20/month plan, handles all text work
- **Image generation:** Midjourney at $30/month (I use the relax queue, not fast)
- **Mockup & listing agent:** Claude again, same plan
- **Mockup compositing:** Canva Pro at $13/month
- **Print-on-demand fulfillment:** Printify at $29/month for the premium tier (worth it for the discount on per-item cost)

Total monthly tooling: $92. I need to sell about four shirts per month at a $12 profit margin to break even. I consistently sell eleven.

## The Step-by-Step Workflow

1. **Brief the concept agent.** I type one sentence: "Niche: cat dad. Audience: men 25-40. Tone: dry humor, not cute." That is it. No mood boards.

2. **Review the ten concepts.** This takes me four minutes. I reject about half. The agent is good at volume, bad at originality, so I am looking for one idea that surprises me. I found my best seller — a cat sitting on a laptop with the text "Remote Supervisor" — in a batch of ten.

3. **Run the image prompts through Midjourney.** I paste all five surviving prompts at once, one per line. Midjourney generates four variations each. I pick the strongest. This step takes roughly six minutes including queue time.

4. **Upscale and clean.** I upscale the chosen image in Midjourney, then drop it into Canva to remove background and check the transparent PNG against a dark shirt color and a light one. If the graphic disappears on black, I regenerate with a white outline added to the prompt.

5. **Agent 3 writes the listing.** I paste the final image URL. It returns title, description, tags, and a shirt color recommendation. I check the tags against what is already selling in my store — if it suggests a tag I already have on twenty products, I swap it for something more specific.

6. **Publish to Printify.** I upload the PNG, select the recommended color, and publish. Total time: about twelve minutes per shirt.

## The Honest Limitation

The pipeline breaks on humor. Agent 1 can brainstorm "dry humor" concepts all day, but the punchline timing that makes a shirt actually funny lives in the gap between image and text, and no agent in my chain understands that relationship. I have published shirts where the graphic is perfect and the caption lands flat. My fix is manual: I write the final text string myself for any shirt that relies on a joke. That costs me an extra three minutes per design and saves me from publishing something embarrassing.

## What I Would Do Differently

If I started over, I would add a fourth agent at the very end — a critic that scores each listing on originality and flags anything that sounds like a shirt I have seen before. I have not built it yet because the manual review in step two catches most problems. But I am close to the point where volume makes manual review unsustainable, and that is the next bottleneck I need to solve.
