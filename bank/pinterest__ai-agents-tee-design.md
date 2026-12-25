# AI agents tee design

# Building a Scalable AI Tee Design Pipeline

I’ve spent years running print-on-demand stores and testing what actually moves the needle on Pinterest. The platform rewards consistency and niche-specific visuals, but manually creating dozens of variants per week burns out any solo founder. That’s why I built an AI-agent-driven design pipeline that runs in the background while I focus on strategy and traffic.

The core of the system is a three-step loop: concept generation, variant scaling, and upload optimization. I use a combination of large language models for copy and theme ideas, and image-generation models trained on my brand’s color palette to produce clean, vector-ready tee fronts. Each design cycle follows this sequence:

1. **Theme extraction** – I feed a niche prompt (e.g., “retro hiking humor” or “caffeinated software developer”) into the agent, which returns five angle options, each with a suggested tagline and target keyword cluster.

2. **Batch visual generation** – The agent prompts the image model four times per theme, varying composition, text placement, and color accent. I capture each output at 300 DPI, remove backgrounds in a batch workflow, and save the SVGs to my product folder.

3. **Pinterest metadata prep** – The agent writes the pin description, selects three hashtags from a fixed set I’ve proven over time, and outputs the file names in the format Pinterest’s algorithm favors: `keyword-color-style.png`.

**What I’ve measured:** Running this pipeline at scale, I average 12–18 publish-ready tee designs per week, with roughly 1 in 4 seeing above-average saves and clicks. The time investment dropped from roughly 8 hours of design work per week to under 90 minutes of oversight.

**The honest trade-off:** The system works best within narrow niches. Broad, fashion-forward themes often require manual refinement because the agent’s style preferences don’t align with current apparel trends. I keep a “human-in-the-loop” step for any design entering a new category, which adds about 15 minutes per collection but protects conversion rates.

The pipeline isn’t a set-it-and-forget-it robot. It’s a repeatable framework that lets me stay visible on Pinterest without sacrificing the design intuition that turns a simple tee into a bestseller.
