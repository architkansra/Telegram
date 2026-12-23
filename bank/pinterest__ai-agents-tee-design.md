# AI agents tee design

# Designing Tee Graphics with AI Agents: A Practical Workflow  

I’ve been turning AI‑generated concepts into printable tee designs for a few years now. Below is the exact process I follow, the tools I rely on, and the one trade‑off I’ve learned to live with.

---

## 1. Define the brief in a single sentence  

> “Create a bold, retro‑futuristic illustration of a robotic gardener tending neon‑glowing plants, limited to a 4‑color palette for screen printing.”

Writing the brief this way forces the AI to respect color‑count constraints from the start.

---

## 2. Generate the base artwork  

| Tool | Settings I use | Why |
|------|----------------|-----|
| **Midjourney v6** | `--v 6 --ar 3:4 --q 2 --stylize 750 --no text, watermark` | High‑detail, 3:4 aspect matches a standard tee front (12 × 16 in). |
| **Stable Diffusion XL (local)** | `sampler: DPM++ 2M Karras`, `steps: 50`, `cfg: 7`, `resolution: 3072×4096` | Gives me a full‑resolution PNG I can edit without up‑scaling artifacts. |

I run three to five prompts per concept, then pick the strongest composition. Typical prompt length: 120‑150 characters.

---

## 3. Clean up the raw output  

1. **Background removal** – `remove.bg` (API) or Photoshop’s “Select Subject” + “Refine Edge”.  
2. **Color reduction** – In Photoshop: `Image → Mode → Indexed Color → 4 colors`, then manually map each index to the exact Pantone values required by the printer (e.g., 185 C, 299 C, 355 C, Black).  
3. **Vectorize line work** – Export the indexed PNG, open in Illustrator, run `Image Trace → 4 Colors → Expand`. This yields clean, editable paths that scale without loss.

---

## 4. Add typography (if needed)  

AI agents still struggle with legible, print‑ready type. I set all copy in Illustrator using a single licensed font (e.g., **Bebas Neue** at 120 pt, tracked 10). I keep the text on its own layer so the printer can swap it later.

---

## 5. Prepare print‑ready files  

| Specification | Value |
|---------------|-------|
| **File format** | PDF/X‑1a (CMYK) + separate PNG (transparent) for DTG |
| **Resolution** | 300 dpi at final size (12 × 16 in → 3600 × 4800 px) |
| **Bleed** | 0.125 in on all sides |
| **Color profile** | US Web Coated (SWOP) v2 |
| **Layer naming** | `Artwork`, `Type`, `Registration` |

I upload the PDF to the fulfillment partner (Printful, Teemill, or a local screen‑print shop) and keep the PNG as a backup for direct‑to‑garment runs.

---

## 6. Test print & iterate  

I order a single sample (usually a 100 % cotton 180 gsm tee). Checklist on the sample:

- **Color fidelity** – Compare printed swatches to Pantone chips.  
- **Registration** – No mis‑alignment between color layers.  
- **Durability** – Wash once (cold, inside‑out) and inspect for cracking.  

If any color shifts > ΔE 2, I adjust the indexed palette in Photoshop and re‑export.

---

## 7. Publish & automate  

Once the sample passes, I add the design to my product catalog via the platform’s API (e.g., Printful’s `POST /sync/products`). I tag the SKU with `ai‑generated:true` so future analytics can separate human‑drawn from AI‑assisted work.

---

## Honest limitation  

**Fine typography and micro‑detail still require a human hand.**  
Even with the latest diffusion models, letterforms below 12 pt or intricate linework (e.g., filigree) come out jagged or miss‑registered after vectorization. I budget ~15 minutes per design to manually rebuild any text or ultra‑fine elements in Illustrator. If you need a design that’s 90 % type‑heavy, the AI shortcut saves little time.

---

### Quick reference cheat‑sheet  

| Step | Tool | Key command / setting |
|------|------|-----------------------|
| Prompt | Midjourney / SDXL | `--ar 3:4 --q 2 --stylize 750` |
| Upscale | Gigapixel AI (optional) | 2×, “Standard” model |
| Background removal | remove.bg API | `POST /v1/remove` |
| Index colors | Photoshop | `Image → Mode → Indexed Color → 4` |
| Vector trace | Illustrator | `Image Trace → 4 Colors → Expand` |
| Print file | Illustrator → Export | PDF/X‑1a, 300 dpi, 0.125 in bleed |
| Sample order | Printful / local shop | 1 pc, 180 gsm cotton |
| Catalog sync | Printful API | `POST /sync/products` |

Follow the sequence, respect the color‑count constraint early, and you’ll consistently turn AI concepts into sellable tee graphics without surprise re‑prints. Happy designing.
