# AI agents tee design

# Designing T-Shirts With AI Agents: My Workflow

I run a small print-on-demand shop and for the last two years I've used AI agents to handle the boring middle of t-shirt design—ideation, variation, and cleanup—while keeping final art decisions human. This is the workflow that actually sticks, not the hype version.

## The pipeline in five steps

**1. Brief the agent like a junior designer, not a magic box.**

I give it a structured prompt with four fields: niche, audience, mood, and constraints. Example: "Niche: mushroom foraging. Audience: 25-40 outdoor hobbyists. Mood: vintage botanical. Constraints: two colors max, no text, must read at 4 inches." The constraint line does more work than the rest combined. Without it I get busy, unusable art.

**2. Generate in batches of 12, not 4.**

Four feels efficient until you realize you're just picking the least bad option. Twelve gives enough spread that one usually has a composition I can build on. I generate on a tool that outputs 1024x1024 PNGs and I don't touch the upscale button yet.

**3. Curate hard.**

I sort the twelve into three buckets: use as-is (rare, maybe one), edit and use (three to four), and discard (the rest). My discard rate sits around 60 percent. That number matters because it means my "AI does it all" friends are publishing worse shirts than they think.

**4. Vectorize and prep for print.**

This is the step most tutorials skip. Raster art at 1024px prints soft on a tee. I run keepers through a vectorizer, clean nodes by hand—usually removing 30 to 50 percent of stray points—then export SVG and convert to 300 DPI PNG at the final garment size. For dark shirts I build a separate white-ink underbase layer and verify contrast on a mockup.

**5. Mockup and size check before listing.**

I drop the art on a garment mockup at actual print dimensions, typically 12 to 14 inches wide for adult tees. If text or fine lines blur at arm's length on screen, they'll blur on fabric. I've killed designs at this stage that looked great zoomed in.

## The honest trade-off

Speed is real on the front half—ideation that took me an afternoon now takes twenty minutes. But the back half, vector cleanup and print prep, still eats time, and it's the part where AI gives me the least help. I'm faster overall, but not ten times faster. Also, the agent has no taste for what sells; it has taste for what looks plausible. I still pull sales data from my own shop to decide which directions to feed back in.

## One limitation worth saying out loud

Anything with readable text, faces, or hands still needs manual reconstruction. I treat those as sketches, not finals. The agent's confident mistakes in those areas are subtle and expensive if you don't catch them before printing.

If you're starting, copy my constraint line format and force yourself to vectorize. Those two habits fixed most of what went wrong for me.
