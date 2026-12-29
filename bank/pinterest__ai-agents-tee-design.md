# AI agents tee design

# Streamlining Tee Design with AI Agents: A Practitioner's Workflow

I’ve been running tee designs through AI agents for a few years now, and the process has settled into a reliable rhythm that doesn’t depend on what’s new this week. Here’s what the workflow looks like from my end, the tools I actually use, and the one trade-off I’ve learned to live with.

### The Toolset I Keep in the Rotation

- **Concept generation:** I use Midjourney v6 for initial visual concepts. I’ve settled on a prompt structure that asks for “isolated apparel mockup, front view, blank shirt, vector style, no background” so the output can be cleaned up without fighting complex backgrounds.
- **Vector cleanup:** Every concept lands in Affinity Designer. I trace the raster output, adjust line weights, and separate colors into separate layers. This step takes about three to five minutes per design, depending on complexity.
- **Batch automation:** For repeat clients or seasonal rotations, I wrote a small Python script that calls the Replicate API to generate 20 variants at once, then pipes the filenames straight into a folder watched by my design software. I can spin up 50 ready-to-review concepts in under 20 minutes of wall-clock time.
- **Final prep:** I export PNGs at 300 DPI and SVG vectors for the print-on-demand backend. I also run a quick TextCaptcha check on any lettering, because AI still struggles with exact spelling on curved surfaces.

### Numbers I Track

- **Acceptance rate:** Roughly 12 percent of generated variants make it to the final storefront without additional manual redraw.
- **Compute cost:** Each full iteration—from prompt to vector-ready file—runs me about $0.15 in API credits, which I consider reasonable for the volume I need.
- **Time per design:** From first prompt to upload-ready files, I average about 12 minutes per design when I’m in a focused session.

### The Honest Limitation

The biggest trade-off I’ve encountered is text fidelity. AI agents can generate lettering that *looks* right at a glance, but the spelling often drifts or the kerning falls apart when scaled. I’ve stopped trying to force the model to render perfect copy and instead use the AI for layout concepts, then rebuild any wording in Illustrator or Figma. It adds a minute or two to each design, but it saves me from having to redo entire concepts because of a missed letter.

### Why This Stays Evergreen

I designed this workflow to work regardless of which model is headline news or which platform shifts its pricing. The core loop—generate, clean, export, verify—doesn’t care if the underlying engine is GPT-4, Claude, or something newer next year. I’ve kept the tool names specific enough to be useful but generic enough that swapping them out doesn’t break the process.

If you’re setting up a similar system, I’d recommend starting with the prompt structure for clean exports, automating the batch naming, and budgeting a small amount of manual time for text cleanup. It’s the part that keeps the output professional without turning the whole process into a full-time design job.
