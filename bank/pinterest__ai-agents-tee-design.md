# AI agents tee design

# Designing Tee Graphics with AI Agents: A Step‑by‑Step Workflow That Scales

I’ve been turning AI‑generated art into printable tee designs for a few years now, and the process has settled into a repeatable pipeline that I can hand off to a virtual assistant or run myself when a new niche pops up. Below is the exact workflow I use, the tools I rely on, the numbers that keep quality consistent, and the one trade‑off I still wrestle with.

---

## 1. Define the Brief Before Opening Any Tool

| Item | Detail |
|------|--------|
| **Target niche** | e.g., “retro‑gaming”, “minimalist botanical”, “motivational quotes for developers” |
| **Print specs** | 12 in × 16 in (30.5 cm × 40.6 cm) at 300 DPI → 3600 px × 4800 px |
| **Color mode** | CMYK for screen‑print, RGB for DTG (I keep both versions) |
| **File format** | PNG with transparent background + vector‑ready SVG for future scaling |
| **Quantity goal** | 5‑10 unique designs per batch, each ready for a Pinterest pin and a Shopify listing |

Writing this brief first prevents the “prompt‑drift” that wastes hours on off‑brand images.

---

## 2. Prompt Engineering in a Text‑to‑Image Model

**Primary model:** Stable Diffusion XL (local GPU, 24 GB VRAM) – gives me full control over seed, steps, and negative prompts.  
**Backup model:** Midjourney v6 (via Discord) when I need a quick style reference.

### Prompt template I reuse

```
<subject>, <style>, <color palette>, <composition>, <technical specs>
```

**Concrete example** (retro‑gaming tee):

```
pixel‑art arcade cabinet, 1980s synthwave neon palette, centered composition with subtle vignette, 3600x4800, 300dpi, clean edges, no text
```

### Iteration numbers

| Iteration | What I change | Typical count |
|-----------|---------------|---------------|
| **Seed sweep** | 5‑7 random seeds, same prompt | 5 |
| **Prompt tweak** | Add/remove “glow”, “grain”, “halftone” | 3 |
| **Negative prompt** | “blurry, watermark, text, low contrast” | fixed |

I keep a spreadsheet logging seed, prompt, and a quick visual rating (1‑5). Only ratings ≥4 move forward.

---

## 3. Upscale & Clean‑Up

1. **First upscale** – Real‑ESRGAN (4×) on the chosen 1024 × 1024 output → 4096 × 4096.  
2. **Crop to final canvas** – Center‑crop to 3600 × 4800 in Photoshop (or Affinity Photo).  
3. **Edge refinement** –  
   * Select > Color Range → “Black” (or darkest tone) → Refine Edge (Radius 2 px, Contrast 30%).  
   * Create a layer mask; paint out stray pixels manually (usually <2 % of the canvas).  
4. **Color conversion** – Convert to CMYK (U.S. Web Coated SWOP v2) for screen‑print; keep an RGB copy for DTG.

**Time cost:** ~12 minutes per design for the clean‑up pass.

---

## 4. Vectorization for Future Flexibility

Even though the final print is raster, I run the cleaned PNG through **Vectorizer.ai** (SVG output, 2‑color simplification).  
*Result:* a 2‑layer SVG (line art + fill) that can be recolored instantly for seasonal campaigns without re‑generating the raster.

**Limitation:** Vectorizer.ai struggles with fine gradients; I lose the subtle synthwave glow. I accept this because the vector is only a backup for recolor‑only jobs.

---

## 5. Mock‑Up Generation for Pinterest Pins

1. **Template** – 1000 × 1500 px (2:3) Pinterest pin canvas in Canva.  
2. **Place design** – Center the tee mock‑up (front view) using the “T‑shirt Mockup” element (free library).  
3. **Add overlay** – 10 % opacity brand logo bottom‑right, 2‑line headline in Montserrat Bold (e.g., “Retro Arcade Vibes”).  
4. **Export** – PNG, 150 DPI, <500 KB (Pinterest’s sweet spot for fast load).

I batch‑export 5 pins per design (different background textures) → 25 pins per batch.

---

## 6. Upload & Metadata

| Platform | Fields I fill |
|----------|---------------|
| **Pinterest** | Title (≤100 chars), Description (≤500 chars, 3‑4 keywords), Alt text (design description), Link to product page |
| **Shopify** | Product title, description (same copy as pin), tags (niche, style, color), price, inventory SKU |
| **Printful / Printify** | Upload PNG (transparent), select “Front print”, set placement (center, 11 in width), confirm CMYK preview |

All metadata lives in a single Airtable base; a Zapier flow pushes new rows to both Pinterest and Shopify automatically.

---

## 7. Quality‑Control Checklist (Run Before Every Publish)

- [ ] Resolution ≥300 DPI at final print size  
- [ ] No stray pixels on transparent background  
- [ ] CMYK preview matches RGB intent (ΔE < 2)  
- [ ]
