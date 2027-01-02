# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I run a small print-on-demand operation. I've been designing tees on and off for several years, and about eighteen months ago I started using AI agents to handle parts of my workflow that were eating hours I didn't have. I'm not talking about typing a prompt into Midjourney and uploading the result. I'm talking about chaining tools together so that an agent can take a niche idea from concept to a listed product with minimal hand-holding from me.

Here's the exact setup, what works, what doesn't, and where I still have to do everything myself.

## The Stack I Actually Use

Four tools form the backbone of my agent pipeline:

1. **GPT-4 via API** — handles copywriting, niche research synthesis, and prompt engineering for image generation.
2. **Stable Diffusion XL** (self-hosted on a RunPod instance at roughly $0.45/hour) — generates the actual graphic art.
3. **Custom Python scripts** — glue logic that passes outputs from one step into the next, handles upscaling, background removal, and file prep for print providers.
4. **Printful API** — pushes finished designs directly to product listings without me touching a dashboard.

I built the orchestration layer in Python using a simple state machine. Each design moves through stages: `niche_idea → copy_concept → image_prompt → generated_image → upscaled_asset → listed_product`. A failed step halts the pipeline and flags the design for my review. Nothing auto-publishes without passing through a final manual check.

## Step One: Niche Research and Concept Generation

I feed the agent a seed list of audiences I've identified as underserved (nurses who garden, retro synthwave fans who lift weights, people who collect vintage maps and also care about sourdough). The agent takes that seed and generates 15–20 specific design concepts per seed. Each concept includes:

- A working title
- The humor angle or visual metaphor
- Three to five keywords a buyer might search
- A suggested color palette direction

I review these in a spreadsheet. I typically kill about 60% of what the agent generates. The survivors move forward. This filtering step is non-negotiable — raw AI output is mediocre more often than it's brilliant.

## Step Two: Prompt Engineering the Image

For each surviving concept, the agent writes a detailed Stable Diffusion prompt. I've spent months tuning the prompt template the agent uses. It always includes:

- Style anchor (e.g., "vintage screen print, limited color palette, bold outlines")
- Subject description pulled from the concept
- Negative prompts (no gradients, no photorealism, no text rendering — I add all text in Canva afterward because AI-generated text on shirts looks terrible)
- Composition constraints (centered, suitable for 12x16 inch print area)

The agent also generates three prompt variations per concept. I generate all three in Stable Diffusion, pick the best one, and sometimes re-run with minor tweaks.

## Step Three: Image Processing

Once I select a generated image, a Python script handles the rest automatically:

- **Upscaling** via Real-ESRGAN at 4x resolution to hit print-ready dimensions
- **Background removal** using the rembg library
- **File conversion** to PNG with transparency, verified at 300 DPI
- **Mockup generation** — the script composites the design onto a blank tee template using PIL for listing photos

Each of these steps takes seconds. The whole processing chain runs in under a minute per design.

## Step Four: Listing and Publishing

The agent writes the product title, description, and selects tags for my print-on-demand platform. I've trained it on my top-performing listings so the tone matches what has actually converted buyers. It pushes the finished design to Printful via API, attaches the mockups, and sets the base product (I standardize on Bella+Canvas 3001 for most niches).

## What Works Well

**Volume with consistency.** I can push 20–30 designs through the pipeline in a single working session. Before automation, I could manage maybe 5–7 per week doing everything manually. The agent doesn't get bored or sloppy on design number 18.

**Prompt quality improves over time.** I keep a log of which prompts produced the best images and feed those examples back into the agent's context. It's gotten noticeably better at predicting what will render cleanly versus what will produce artifacts.

**Mockups and listings are the real time-saver.** Honestly, the image generation was never my biggest bottleneck. Writing descriptions, formatting mockups, and filling out listing fields was. Automating that alone cut my per-design time from about 45 minutes to under 10.

## What Doesn't Work

**Genuine originality.** The agent can remix, combine, and iterate. It cannot look at a cultural moment and produce a design that feels culturally inevitable. Every design that has broken $1,000/month for me started as a human idea — a specific joke I thought of, a frustration I felt, an inside reference from a community I belong to. The agent executes. I still have to originate.

**Text-heavy designs.** I've tried having the agent handle typography placement and custom lettering. It's worse than doing it myself in Canva or Illustrator every single time. AI-generated text has kerning issues, looks generic, and print providers sometimes reject it for resolution problems.

**Complex illustrations.** If a design requires more than roughly 3–4 visual elements composed together, Stable Diffusion starts producing incoherent results. Simple, bold graphics — one strong image with a tagline — work best. Detailed scenes, multi-character compositions, anything with fine text embedded in the art: these still require manual illustration or heavy post-processing.

## The Honest Trade-Off

Self-hosting Stable Diffusion and maintaining a Python pipeline means I'm responsible for infrastructure. GPU availability on RunPod fluctuates. Dependencies break when libraries update. I spend maybe 2–3 hours per month on maintenance that I wouldn't think about if I was just using a SaaS tool like Creative Fabrica or Placeit. For some people, that maintenance cost outweighs the time saved. I think it's worth it at my volume, but if you're only making 5 designs a month, a simpler tool probably serves you better.

## Getting Started If You Want to Try This

You don't need to build the full pipeline on day one. Start with one piece:

- If writing listings takes you forever, set up a GPT-4 script that takes a design description and outputs title + bullets + tags in your platform's format.
- If coming up with concepts is the bottleneck, build a simple prompt that takes a niche and returns 20 concepts with keywords.
- If image generation is your slow step, experiment with SDXL prompts using a consistent style template until you find one that matches your aesthetic.

Automate the slowest part first. Add pieces as you go. The whole system is only as good as the human filtering at each stage — and that filtering is where the actual earning power lives.
