# AI agents tee design

# Designing T‑Shirt Graphics with AI Agents

I create t‑shirt graphics by pairing a generative AI agent with a few disciplined design steps. The workflow is repeatable, measurable, and works whether the article is read tomorrow or years from now.

## Choose the right AI agent  

I start with a text‑to‑image model that offers high‑resolution output and fine‑grained prompt control. My preferred options are:

* **Stable Diffusion XL** – runs locally on a GPU with 16 GB VRAM, giving me full control over seed values and inference steps.  
* **Midjourney** – a cloud service that returns 1024×1024 images by default; I upscale to 4K when needed.  

I test both on a simple logo brief and note the average render time: Stable Diffusion XL averages 12 seconds per image, while Midjourney averages 8 seconds after upscaling. The local option wins for batch work because I can run 20 jobs simultaneously without extra cost.

## Craft a concrete prompt  

A good prompt is a balanced recipe. I structure it with three parts:

1. **Subject** – a single visual element (e.g., “a stylized mountain range”).  
2. **Style reference** – a concrete art movement or designer (e.g., “in the style of mid‑century modern illustration”).  
3. **Composition directive** – placement and negative space (e.g., “centered with 30 % empty sky above”).  

I keep the token count under 50 to avoid dilution. Example prompt:

```
mountain range, mid-century modern illustration, centered, 30% empty sky above, flat colors, 4‑color palette
```

## Generate and iterate  

I run the prompt at a resolution of **4500 × 6000 px** (300 DPI for a 12 × 16‑inch print). The initial output often needs 2–3 refinement cycles:

* **Iteration 1:** Adjust the color palette (e.g., replace “flat colors” with “Pantone 186C, 2945C, 7479C, 7545C”).  
* **Iteration 2:** Change the composition directive (“shift the mountain to the lower third”).  
* **Iteration 3:** Add a subtle texture (“add a grainy paper overlay, 10 % opacity”).

Each cycle consumes roughly 15 seconds on my local GPU. I stop when the design meets two criteria: (a) the main element is recognizable at 10 % scale, and (b) the file size stays below **5 MB** for easy handling in downstream tools.

## Refine with vector tools  

After the AI generates a raster image, I import it into **Adobe Illustrator**. I trace the artwork to create a clean vector file:

* **Trace settings:** “Paths: 100 %”, “Corners: 25 %”, “Noise: 10 %”.  
* **Result:** A vector file under **150 KB**, scalable without quality loss.

I then apply the final color palette, ensuring each color is defined in **CMYK** for print consistency. The total file size after export (PDF‑print) is **3.8 MB**.

## Prepare the print‑ready file  

My production checklist includes:

| Item | Specification |
|------|----------------|
| Canvas size | 4500 × 6000 px (12 × 16 in @ 300 DPI) |
| Color mode | CMYK |
| Bleed | 0.125 in on all sides |
| File format | PDF/X‑1a |
| Max colors | 4 (to control printing cost) |

I embed a 300 DPI raster version as a fallback for printers that require bitmap input.

## Test print and adjust  

Before committing to a full run, I order a single proof from the printer. I compare the proof against the on‑screen design:

* **Color shift:** The Pantone 186C appears slightly muted; I increase its CMYK value by 5 % to compensate.  
* **Line weight:** The traced vector lines are 0.25 pt; the proof shows they render as 0.3 pt, so I thicken the strokes in Illustrator.

The trade‑off is time: each proof cycle adds roughly 2 days to the project schedule, but it prevents costly re‑prints.

## Honest limitation  

The primary limitation I face is **control over fine detail**. AI agents excel at broad shapes and color blocks, but they struggle with intricate line work or subtle gradients. When I need a design that relies on delicate stippling or micro‑text, I must manually add those elements in Illustrator, which adds an extra step and extends the overall workflow by about 20 %.

---

By following these concrete steps — selecting an AI agent, crafting a concise prompt, iterating with measurable checkpoints, converting to vector, preparing print‑ready files, and testing with a proof
