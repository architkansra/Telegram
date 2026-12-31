# AI agents tee design

## AI Agents Tee Design

I design t‑shirt graphics using autonomous AI agents, and the workflow is straightforward enough to repeat for any concept. Below is the exact process I follow, with the tools, settings, and numbers that keep the output print‑ready.

**1. Define the visual concept**  
I write a one‑sentence description of the design idea, focusing on shape, color, and theme. Example: “A minimalist mountain silhouette with a single pine tree, rendered in flat teal and charcoal.”

**2. Choose the AI agent**  
I run Stable Diffusion XL through the Automatic1111 web UI. The model version is the 1.0 release, and I enable the “High‑resolution fix” toggle.

**3. Set the generation parameters**  
- Sampler: Euler a  
- Steps: 30  
- CFG scale: 7  
- Width/Height: 1024 × 1024 pixels  
- Seed: fixed at 12345 for reproducibility  

These numbers give a crisp raster that scales cleanly to 300 DPI for screen‑printed fabric.

**4. Craft the prompt**  
I prepend style cues and constraints: “flat illustration, vector style, limited to two colors, no text, high contrast, clean lines.” I keep the prompt under 25 words to avoid dilution of the core idea.

**5. Generate and iterate**  
I submit the prompt five times, each with a different random seed. I select the image that best matches the silhouette shape and color balance. The chosen file is saved as a PNG with lossless compression.

**6. Refine in a raster editor**  
I open the PNG in Affinity Photo. I adjust the contrast curve to sharpen edges, and I apply a “posterize” filter to reduce the palette to exactly two colors, matching the print‑ready requirement. I then export a 300 DPI PNG, confirming the dimensions are 3000 × 3000 pixels for a 10 × 10 inch print area.

**7. Prepare for production**  
The final file is uploaded to the print‑on‑demand platform. I verify that the platform accepts PNG files up to 25 MB and that the color profile is set to sRGB, which most textile printers use.

### Honest limitation / trade‑off
The main trade‑off is color fidelity. AI‑generated images often contain subtle gradients that translate poorly to the limited spot‑color inks used for screen printing. I must simplify the palette to two colors, which can make the design feel less nuanced compared to a hand‑drawn illustration. This simplification speeds up production but reduces the depth of tonal variation.

Overall, the process delivers a repeatable, high‑quality tee design without relying on manual drawing skills, and the concrete numbers ensure the file meets print specifications every time it is used.
