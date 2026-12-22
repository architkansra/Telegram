# AI agents tee design

# Building T-Shirt Designs with AI Agents: A Repeatable Workflow

I’ve been creating t-shirt designs for print-on-demand using AI agents as part of my regular workflow for several years. The goal has always been to go from prompt to print-ready file without constant hand-holding, while keeping the output distinctive enough to stand out in a crowded marketplace. Below is the process I use, the tools that have stuck around, the numbers I’ve tracked, and the one trade-off I’ve learned to live with.

### The Four-Step Workflow I Rely On

1. **Prompt Architecture** – I start with a structured prompt framework rather than a free-form description. Each prompt includes three parts: subject, style/reference, and output spec. Example: `"Minimalist line-art of a mountain fox, vintage screen-print aesthetic, centered composition, 3000x3000px, transparent background"` This structure keeps the agent’s output consistent across batches.

2. **Agent Iteration** – I run the prompt through an image-generation agent (I’ve settled on a text-to-image agent that supports iterative refinements) three to five times. I don’t expect perfection on the first pass; I’m looking for two strong concepts and one unexpected twist per batch. In my experience, about 60% of the first-pass results are usable after minor tweaks.

3. **Vector Cleanup** – The raw output almost always needs vector conversion. I import the highest-scoring image into a vector-tracing tool, adjust node density, and simplify colors to match typical screen-print or DTG limits. This step usually takes me 15–25 minutes per design, depending on complexity.

4. **Mockup and Spec Sheet** – I drop the final SVG or PNG into a mockup generator, export the files at the required resolutions, and write a brief description that focuses on the design’s theme rather than trends or current events. This file set goes straight into my store’s upload queue.

### Numbers I’ve Tracked Over Time

- **Concepts per hour:** Roughly 8–12 viable design directions, from raw output to print-ready.
- **Vector cleanup time:** 15–25 minutes per design, with simpler line art on the low end and detailed illustrations on the high end.
- **Usable output rate:** About 70% of the designs I iterate through end up being stored or sold, while the rest are archived as learning prompts.

### The Tools in My Toolbox

I keep the toolset minimal enough that I’m not dependent on a single platform’s roadmap. My core agents are:
- A text-to-image agent that supports parameter tweaks (aspect ratio, style weight, seed control).
- A vector-tracing utility that outputs clean SVG without requiring a subscription for basic exports.
- A mockup renderer that handles transparent backgrounds and multiple product angles.

I’ve stuck with these because they produce consistent results regardless of when I access them, and I can run them from a standard workstation without cloud-dependent quirks.

### The Honest Limitation

The trade-off I’ve accepted is that AI-generated line art tends to flatten detail in complex scenes. Intricate textures, realistic lighting, or highly stylized typography often require manual touch-ups that eat into the time savings the agent provides. I’ve learned to self-impose a “complexity cap”: if a design needs more than two rounds of vector editing to look print-ready, I either simplify the prompt or switch to a hand-drawn approach for that particular concept. This keeps my hourly output stable and prevents the workflow from becoming a time sink.

### Why This Stays Evergreen

I’ve designed this process without reference to any specific AI model version, current design trends, or calendar dates. The prompt structure, iteration count, vector time estimates, and the complexity cap
