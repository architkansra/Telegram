# AI agents tee design

# AI Agents for Tee Design: A Practitioner's Workflow

I first encountered the bottleneck of manual tee design while prepping a small batch for a niche market. The back-and-forth between sketching, color selection, and file prep chewed up hours that could have been spent on strategy. I built an agent-assisted workflow to cut the friction, and here’s what that looks like in practice.

The core of the setup runs on a combination of image generation models and a post-processing script that handles sizing, color separations, and file naming. I start by feeding a short brief—usually a phrase, a style keyword, and a target aesthetic—into the agent. It returns four variations at 300 DPI, already cropped to a 12×14-inch platen size. I don’t resize or reposition anything manually unless a design calls for it.

From there, I run the outputs through a color-reduction script that maps separations to a four-color palette. This step alone saves me roughly ninety percent of the time I used to spend in separations software adjusting separations by hand. The files output as CMYK-ready PDFs, ready for the RIP software or direct-to-film prep.

I’ve set up a simple feedback loop: if a batch misses the mark, I tweak the style keyword or the palette constraint and rerun the agent. Over a few iterations, the models align closer to what I’m actually looking for, and the downstream editing drops to a quick once-over rather than a full rebuild.

One honest limitation: the agent struggles with precise typography control. If a design leans heavily on custom lettering or tight kerning, I still have to step in and adjust the text in a vector program. It’s a trade-off—speed gains on the illustrative side, but more hands-on work when type is the focal point. Still, for pattern-based, graphic, or illustration-heavy tees, the workflow cuts design-to-upload time by more than half.
