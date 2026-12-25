# AI agents tee design

# Running an AI‑Agent‑Driven T‑Shirt Design System

I built this workflow because I needed to move from a single concept per day to a steady stream of sellable designs without sacrificing the hand‑crafted feel that converts browsers into buyers. The system isn’t magic; it’s a series of calibrated steps I run repeatedly, adjusting only the brief each time.

**The pipeline I use**

1. **Brief generation** – I start with a one‑sentence brief (e.g., “minimalist mountain range for a hiking group”) and feed it to a locally run AI agent that expands it into a structured prompt: subject, style, color palette, composition rules, and output specs. I keep the prompt under 40 tokens so the agent stays focused and predictable.

2. **Image generation** – The agent calls Stable Diffusion XL with a fixed seed range (I usually test 4–6 seeds per brief) and outputs PNGs at 300 dpi with transparent backgrounds. I limit the color palette to three spot colors upfront because that’s what most print‑on‑demand platforms require for accurate separations later.

3. **Vector cleanup** – I take the top two outputs into Adobe Illustrator’s Image Trace, adjust the path precision to 0.5 px, and clean up stray nodes. If I’m feeling efficient, I run the traced SVG through a lightweight auto‑simplification script that reduces node count by ~35 % without losing detail.

4. **Mockup and upload** – I drop the final SVG/PNG into a standard mockup template (180 gsm cotton, front‑center placement), export at 2000 px width, and push the file to the store’s API. I keep the file name format consistent: `brief‑topic‑variant‑seed#.png`.

**What I’ve measured**

Over a six‑week period, I averaged 9.2 usable variants per hour from the agent, compared to 2.1 from manual sketching‑to‑vector work. The agent excels at rapid iteration on low‑complexity concepts (type‑only, geometric, silhouette‑based), but the vector‑cleanup step still eats about 12 minutes per design.

**The honest trade‑off**

The system gives me speed and volume, but it nudges me toward safer, more generic aesthetics. If I want a design that feels truly distinct—something that leans into hand‑drawn texture or cultural nuance—I have to step in and override the agent’s default prompt structure. The trade‑off is that those “hand‑crafted” takes add two to three hours of work per design, which defeats the purpose of the automated pipeline for bulk SKU launches.

**Bottom line**

I keep the agent running for the heavy lifting—generating dozens of options, testing color combos, hitting the volume targets—while I reserve the final polish for the handful of designs that actually need a human touch. The workflow lives or dies by how tight the brief is; the more specific I am about constraints (color limit, file format, printing method), the less time I spend fixing the agent’s output later.
