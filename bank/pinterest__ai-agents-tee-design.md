# AI agents tee design

# AI Agents for Tee Design: A Practitioner's Workflow

I’ve spent years balancing creative direction with production constraints in apparel. A couple of years ago, I started integrating AI agents into my tee design process, not to replace the art, but to handle the repetitive heavy lifting that used to eat up my day.

**What I actually use**

I start with a short, specific prompt that describes the vibe, audience, and technical constraints (garment color, print method, line-weight limits). My current stack includes:

- **Midjourney v6** for initial concept grids. I run four variations per prompt, then upscale the two that hold up at 300 DPI.
- **Runway Gen-2** for quick mockup iterations on different shirt silhouettes without reshooting models.
- **A custom Python script** that calls the OpenAI Assistants API to batch-generate color palettes and line-weight adjustments based on a base vector. This alone cuts my per-design setup time from roughly two hours to under fifteen minutes.

**The step-by-step I follow**

1. **Define constraints first.** I always specify print method (DTG, screen print, sublimation), max colors, and target fabric color. The AI agent respects these much better when they’re locked in upfront.
2. **Generate a concept grid.** Four prompts, four directions. I don’t look for a “winner” immediately; I look for usable elements— a line quality here, a color balance there.
3. **Vector trace and clean up.** I bring the chosen raster into Illustrator’s Image Trace, then use the AI agent to suggest simplifications that keep the design printable. I’ve found that asking the agent to “reduce node count by 40% while preserving silhouette” yields a clean SVG in one click.
4. **Color separation test.** The agent runs a quick simulation of how the palette will look on both light and dark shirts. If the contrast drops below a threshold, I adjust the prompt and rerun.
5. **Final mockup and upload.** I drop the cleaned vector into a plain-product mockup, export at the required resolution, and tag the design for my storefront.

**One honest trade-off**

The biggest limitation I’ve hit is with truly niche or highly stylized aesthetics. The agents excel at clean line work, vintage distress, and balanced compositions, but when I need something that breaks the mold—hand-drawn irregularities, complex narrative illustrations, or culturally specific motifs—I still have to step in and do the heavy lifting myself. The agent speeds up the 80% of the work that’s formulaic, but the final 20% still demands my hand.

If you’re toggling AI into your own tee workflow, I’d recommend starting with a single constraint—color limit or garment type—and letting the agent earn its keep there before expanding. The sweet spot isn’t full automation; it’s using the agent to clear the runway so the creative parts actually get runway time.
