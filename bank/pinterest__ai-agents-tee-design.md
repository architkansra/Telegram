# AI agents tee design

# AI Agents + Tee Design: A Practical Workflow That Stands the Test of Time

I’ve spent years balancing art and automation in merch. When I first tried running an AI agent to generate shirt graphics, I expected magic. What I got was a framework that required direction, cleanup, and a few hard lessons about what the tech can’t do on its own.

The core setup is simple: an agent that pulls prompt ideas from a niche keyword list, runs them through an image model, selects the best outputs, and exports files ready for print-on-demand uploads. I’ve settled on a four-step loop that I repeat for each collection:

1. **Keyword research using a static list** – I keep a curated spreadsheet of 40+ evergreen themes: botanical linework, celestial geometry, vintage wordplay, minimalist mascots, retro arcade motifs. I don’t chase what’s “trending”; I rotate through categories that have sold consistently for years.

2. **Prompt assembly** – The agent strings together a template I built: `[adjective] [subject] in [style], vector-ready, flat color palette, no background, 300 DPI equivalent`. I’ve found that keeping the style tag constant (e.g., “line art,” “flat retro”) and varying the subject/adjective creates repeatable results without the model drifting into noisy detail.

3. **Batch generation and culling** – I run 8–12 variations per prompt, then flag the top 2–3 for manual touch-up. The agent outputs PNGs at 2000×2000 pixels, which I import directly into Illustrator’s “Image Trace” preset for vector cleanup. This step alone saves me roughly 6–8 hours per collection compared to starting from scratch.

4. **Export and upload** – Final SVGs are exported at 12×12 inches at 300 DPI equivalent, with a transparent background. I’ve set up a simple folder structure on my computer so each design lands in the correct POD platform upload area without renaming files mid-process.

**One honest trade-off I’ve accepted:** The agent is fast and consistent, but it lacks genuine cultural intuition. Sometimes a prompt that scores well on technical metrics (clean lines, proper palette) ends up feeling generic on shirt. I’ve learned to reserve the first design slot in every collection for a hand-drawn or heavily edited piece, just to keep the line fresh and prevent the store from feeling like a template shop.

If you’re setting this up yourself, start with the keyword list and the prompt template. The rest is just iterating until the batch culling ratio clicks for your style and your print-on-demand provider’s file requirements. The system pays off when you treat the agent as a draftsman, not a final artist—and I’ve found that mindset keeps the work evergreen.
