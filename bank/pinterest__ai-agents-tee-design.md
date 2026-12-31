# AI agents tee design

# AI‑Powered Tee Design Workflow

I’ve built a repeatable system for creating t‑shirt graphics with AI agents, and I’ll walk you through every step, the tools I use, the numbers that keep the process efficient, and the one trade‑off I’ve learned to live with.

## 1. Define the Brief

- **Target audience**: niche hobbyists (e.g., board‑game enthusiasts, retro‑gaming fans).  
- **Design constraints**: maximum 4‑color print, 12 × 12 inch artwork area, 300 DPI resolution.  
- **Deliverables**: a vector‑ready PNG (transparent background) and a layered PSD for future tweaks.

## 2. Generate Concepts with an AI Agent

I use a local Stable Diffusion XL instance running on a GPU with 16 GB VRAM. The workflow looks like this:

1. **Prompt template** – I start with a base prompt such as “a stylized illustration of a [subject] wearing a [clothing item] in a flat‑design style, limited to 4 colors, high contrast”.  
2. **Iterations** – I run 5–6 variations per brief, adjusting only one element per iteration (e.g., change “retro arcade” to “vintage cassette”).  
3. **Selection** – I pick the two strongest candidates based on visual impact and how well they fit the color limit.

*Concrete detail*: each generation takes roughly 12 seconds on my setup, so a full concept round consumes about 1 minute of compute time.

## 3. Refine the Artwork

- **Upscaling** – I feed the chosen PNG into Topaz Gigapixel AI, set to “Standard” mode, 2× scale, which preserves edge sharpness while keeping the file under 2 MB.  
- **Cleanup** – Using Adobe Photoshop, I manually remove any stray pixels and ensure the silhouette is solid black (or the base color) for the DTG printer. This step averages 20–30 minutes per design.  
- **Color separation** – I export a 4‑color palette (CMYK‑compatible) and create separate layers for each color channel. The final PSD stays under 15 MB.

## 4. Prepare for Print

- **File format** – I convert the PSD to a 300 DPI PNG with a transparent background, naming it `design_v1.png`.  
- **Cost check** – My DTG printer quotes $7 per shirt for a 4‑color, 12 × 12 inch print on 100% cotton tees. I factor this into the pricing model to keep the margin above 40 %.

## 5. Test and Iterate

Before committing to a full production run, I order a single prototype. The turnaround is typically 3–4 business days, and the print quality matches the on‑screen preview within 2 % color variance. If the prototype shows any edge‑bleed or color shift, I go back to step 3 and tweak the prompt or the manual cleanup.

## The Honest Limitation

The biggest trade‑off is **manual post‑processing**. While the AI can churn out dozens of concepts in minutes, the need for precise edge cleanup and color separation adds a consistent 30‑minute workload per design. I can’t eliminate this step without risking print errors, so I schedule it as a dedicated block in my weekly calendar to keep the overall turnaround time under 2 hours per design.

## Quick Recap (Numbers at a Glance)

| Step | Tool | Time per Design | Key Metric |
|------|------|----------------|------------|
| Prompt generation | Stable Diffusion XL (local) | 1 min (5‑6 runs) | 5‑6 concepts |
| Upscaling | Topaz Gigapixel AI | 15 seconds | 2×, <2 MB |
| Manual cleanup | Photoshop | 20‑30 min | Pixel‑perfect edges |
| Color separation & export | Photoshop | 5 min | 4‑color PSD ≤15 MB |
| Print cost (prototype) | DTG printer | – | $7 per shirt |

---

This workflow lets me produce fresh, on‑trend tee designs without relying on a constant stream of external commissions. The AI handles the heavy lifting of ideation, while the human touch ensures the final artwork meets the technical demands of high‑quality printing.
