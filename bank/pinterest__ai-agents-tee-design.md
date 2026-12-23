# AI agents tee design

# How I Design AI Agent T-Shirts That Actually Sell

I've been running a print-on-demand storefront for three years, and the single biggest shift in my workflow was learning to treat AI not as a one-click image generator but as a small team of agents with separate jobs. When I let one prompt do everything, I got muddy, generic tees. When I split the work into specialized agents — concept, art direction, generation, cleanup, mockup — my approval rate on designs went from roughly one in eight to about one in three, and my best-selling shirt of last year was produced entirely inside that pipeline.

Here's the exact system I use, with the tools, settings, and one trade-off I still haven't solved.

## The agent split

I run five roles in a fixed order. Each one hands a structured artifact to the next, not just a chat message.

1. **Concept agent.** I give it a niche and a product type (e.g., "retro tech wear, unisex tee, $24 price point"). It returns a creative brief: theme, color palette with hex codes, typography style, and three layout options. I constrain it to a JSON schema so the downstream agents can parse it reliably. Roughly 40% of my concepts get rejected at this stage, which is cheap — I'd rather kill ideas before generating pixels.

2. **Art direction agent.** Takes the brief and expands it into a generation prompt, a negative prompt, and a style reference list (e.g., "1970s screen print, limited palette, halftone texture"). It also specifies garment color and print area dimensions. This agent is where most of the quality lives; I spent two weeks tuning its system prompt and it repaid the effort immediately.

3. **Generation agent.** I route this to an image model with seed control. I request four variants per brief at 1024×1024, then upscale the strongest to 4096×4096. Seed locking matters here — when a design lands, I can reproduce variations without drifting the style.

4. **Cleanup agent.** This is the unglamorous step that most people skip. I run the winning image through background removal, then vectorize at 80% fidelity with manual node cleanup on anything with fine lines. Screen printers reject soft edges; vector files are non-negotiable for me.

5. **Mockup agent.** It takes the vector, drops it onto three garment colors, and renders front/back lifestyle shots. I review these as a batch, not the raw art, because a design that looks great flat often dies on a shirt.

## Settings I actually use

- Generation: 4 variants, 28–35 inference steps, CFG scale 6–7.5. Above 8 I get overcooked contrast; below 6 the palette goes flat.
- Upscale: 4×, then downscale to 14×18 inches at 300 DPI. That gives me a 4200×5400 px print area with margin to spare.
- Vectorization threshold: 80% fidelity, but I raise it to 90% for designs with thin typography and accept the manual cleanup.
- File delivery: vector plus a 300 DPI PNG fallback, both packaged per design.

## Where this breaks

The honest trade-off: agent pipelines multiply failure modes. When the concept agent misreads a niche, the art direction agent faithfully executes a bad brief, and I don't catch it until mockup review — which means I've spent generation credits and time on a dead end. I've added a cheap "sanity check" step where the concept agent critiques its own brief against a checklist (palette coherence, typography legibility at 6 inches, brand fit), and that catches maybe half the problems. The other half I still catch by eye. If you need 100% hands-off, this system isn't it; it's closer to 70% hands-off, and the remaining 30% is where the money is.

If you're starting, build just the concept-to-generation loop first and run it for two weeks before adding cleanup and mockup automation. The boring steps are where the quality actually compounds.
