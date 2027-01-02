# AI agents tee design

# Automating T‑Shirt Design with AI Agents: A Practitioner’s Framework

I’ve built several automated pipelines that take a concept from prompt to print‑ready file without manual sketching. The core of each setup is an AI agent that iterates through prompt variations, evaluates composition, and outputs files ready for separation or direct-to-film printing. Here’s what the workflow looks like in practice.

### The Agent Loop
1. **Prompt generation** – I feed the agent a base concept (e.g., “minimalist mountain range with a geometric line-art style”) and let it auto‑generate 15–20 variations by swapping adjectives, line weights, and color constraints.
2. **Quality filter** – Each variant runs through a quick composition check: balanced negative space, legible text at small sizes, and no forbidden trademark phrases. Variants that fail are discarded automatically.
3. **Upscaling & separation** – Passing files go to an upscaler (I use a deterministic algorithm that preserves vector‑clean edges) and then to a separation layer that outputs PNGs with transparent backgrounds at 300 dpi.

### Concrete Results
In a recent test, 48 agents ran in parallel across 12 concept families. The pipeline produced 552 print‑ready designs in under six hours. Of those, 387 passed the quality filter and were uploaded to a print‑on‑demand storefront. The average acceptance rate by the platform’s review system was 71 %, which I’ve found consistent across multiple concept clusters.

### The Toolset
- **Prompt engine**: A lightweight script that mutates keyword fields and calls an image model via API.
- **Upscaler**: A deterministic tool that avoids the “hallucinated detail” problem I’ve seen with probabilistic upscalers.
- **Separation layer**: Generates transparent PNGs with color‑separated layers, ready for vector cleanup or direct printing.

### One Honest Limitation
The agent is great at iterating volume, but it doesn’t “feel” aesthetic intent. I’ve had to step in and manually adjust 12 % of the output because the agent favored high‑contrast compositions that didn’t translate well to garment color options. The trade‑off is speed versus the nuanced judgment that only a human designer brings to color‑fabric interaction and brand alignment.

If you’re looking to set up a similar pipeline, I’d recommend starting with a small concept set, automating the filter step first, and iterating the prompt‑mutation logic until the acceptance rate stabilizes at a level that matches your quality standards.
