# AI agents tee design

# Designing T‑Shirt Graphics with AI Agents: My End‑to‑End Workflow  

When I first tried to let an AI agent handle the entire tee‑design pipeline, I expected a magic “one‑click” solution. What I got was a repeatable process that saves me roughly **3–4 hours per design** while still leaving room for my own creative judgment. Below is the exact workflow I use, the tools I rely on, and the one trade‑off I accept every time.

---

## 1. Define the brief in a structured prompt  

| Element | Example |
|---------|---------|
| **Target niche** | “Retro‑gaming enthusiasts, ages 18‑35” |
| **Color palette** | `#0A0A0A, #FF6F00, #FFFFFF` (max 3 colors for screen‑print) |
| **Style keywords** | `pixel art, 8‑bit, glitch, limited palette` |
| **Placement** | `center chest, 12 in × 12 in max` |
| **File specs** | `300 dpi, PNG with transparent background` |

I copy this table into a **Markdown file** (`brief.md`) and feed it to the agent as the first message. Keeping the brief in a file makes it easy to version‑control and reuse for future collections.

---

## 2. Generate concept sketches with a diffusion model  

**Tool:** `Stable Diffusion XL (SDXL) 1.0` running locally on an RTX 3080 (10 GB VRAM).  
**Prompt template (saved as `sketch_prompt.txt`):**

```
A t‑shirt graphic, {style_keywords}, {color_palette}, centered, clean lines, vector‑ready, no text, high contrast --ar 1:1 --v 5 --q 2
```

I run **four batches of 8 images** (32 total) and let the agent pick the top 3 based on a simple CLIP‑score threshold (≥ 0.32). The agent writes the selected filenames to `chosen_sketches.json`.

*Why local?* No per‑image cost, and I can iterate instantly. The downside: the model sometimes produces stray artifacts that need manual cleanup (see limitation below).

---

## 3. Vectorize the chosen raster sketches  

**Tool:** `Adobe Illustrator 2024` (or the free `Inkscape 1.3` if you prefer).  
**Automation:** An Illustrator **Action** called `Trace‑To‑Vector` that runs:

1. **Image Trace** – `High Fidelity Photo` → `Expand`  
2. **Simplify** – `Curve Precision 95%`, `Angle Threshold 10°`  
3. **Color Reduction** – `Recolor Artwork` → limit to the three palette swatches  

The agent triggers the action via a **JavaScript (ExtendScript) script** that loops through `chosen_sketches.json`. Output: three `.ai` files named `design_01.ai`, `design_02.ai`, `design_03.ai`.

*Time saved:* ~12 minutes per design versus manual tracing.

---

## 4. Prepare print‑ready files  

| Step | Action | Tool |
|------|--------|------|
| **Add bleed** | 0.125 in on all sides | Illustrator `Object → Path → Offset Path` |
| **Convert to CMYK** | `Edit → Convert to Profile → US Web Coated (SWOP) v2` | Illustrator |
| **Export** | `File → Export → Export As → PNG (300 dpi, transparent)` + `PDF (Press Quality)` | Illustrator |
| **Naming convention** | `tee_{niche}_{style}_{version}.png` | Manual rename (scripted with a tiny Node.js helper) |

The agent runs the Node helper (`rename.js`) which reads the brief and writes the final filenames into `final_assets/`.

---

## 5. Mock‑up for Pinterest pin  

**Tool:** `Placeit.net` (free tier, 5 mock‑ups/month) – I use the **“Classic Tee – Front View”** template.  
**Automation:** A short **Python script** (`mockup.py`) that:

1. Uploads each PNG via Placeit’s API (API key stored in `.env`).  
2. Downloads the 1200 × 1500 px mock‑up JPEGs.  
3. Adds a subtle watermark (`© MyBrand`) using Pillow.  

Result: three ready‑to‑pin images in `pins/`.

---

## 6. Pin creation & scheduling  

**Tool:** `Tailwind App` (free plan, 20 pins/month).  
**Workflow:**  

1. Drag the three mock‑ups into a new board called `AI‑Tee‑Concepts`.  
2. Use the brief’s niche keywords as the pin description (max 500 characters).  
3. Set a **smart‑schedule** (Tailwind’s “Best Time” algorithm).  

The agent logs the pin URLs in `pin_log.csv` for later analytics.

---

## 7. One honest limitation  

**Artifact cleanup.** Even with a high CLIP‑score filter, SDXL occasionally leaves stray pixels or color bleeding near the edges of the design. The vector‑trace step reduces but does not eliminate them. I still spend **5–10 minutes per design** manually cleaning up the `.ai` file (deleting stray anchor points, fixing color splits). If you need a fully hands‑off pipeline, you’ll have to invest in a higher‑resolution model or a dedicated clean‑up model, which adds cost and latency.

---

## 8. Quick‑start checklist (copy‑paste into your project)

```markdown
- [ ] Write `brief.md` (table format)
- [ ] Run `generate_sketches.py` → `chosen_sketches.json`
- [ ] Execute Illustrator `Trace‑To‑Vector` action via `vectorize.jsx`
- [ ] Run `prepare_print.js` (bleed, CMYK, export)
- [ ] Execute `rename.js` for naming convention
- [ ] Run `mockup.py` → `pins/`
- [ ] Upload to Tailwind, schedule, log URLs
```

---

### TL;DR  

1. **Brief → Prompt → 32 diffusion images → 3 picks**  
2. **Auto‑trace → Vector → Print‑ready PNG/PDF**  
3. **Mock‑up → Pin → Schedule**  

The whole
