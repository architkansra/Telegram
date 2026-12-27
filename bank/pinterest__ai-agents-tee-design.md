# AI agents tee design

# AI‑Powered Tee Design: A Practical Workflow  

I’ve been designing tee graphics for an automated online‑earning platform for years, and the most reliable way to keep the artwork fresh while staying within tight production limits is to let AI agents handle the heavy lifting. Below is the exact workflow I use, broken down into concrete steps, the tools I rely on, and the numbers that keep the process predictable.

---

## 1. Define the Core Parameters  

| Parameter | Value | Why It Matters |
|-----------|-------|----------------|
| Canvas size | 2000 × 2500 px (portrait) | Fits most print‑on‑demand templates without scaling. |
| DPI | 300 | Guarantees crispness on fabric. |
| Color mode | CMYK (converted to RGB for preview) | Prevents surprise color shifts during printing. |
| Brand palette | 4‑color limit (e.g., #1A1A1A, #E63946, #F1FAEE, #A8DADC) | Keeps production costs low and maintains brand consistency. |

---

## 2. Choose the AI Agent  

- **Tool**: Midjourney (v5) for rapid concept generation.  
- **Prompt template** (no time‑bound language):  

```
A minimalist tee design for a fitness brand, featuring a stylized mountain silhouette, bold sans‑serif text "ELEVATE", flat color palette of four colors, centered composition, 2000x2500px, high contrast, clean lines
```

I run the prompt three times, selecting the best output each round. The agent returns a 1024 × 1024 px image, which I upscale using the built‑in “U‑2” upscaler to 2048 × 2560 px while preserving vector‑style edges.

---

## 3. Refine with a Vector Editor  

- **Software**: Adobe Illustrator (2022 version or later).  
- **Process**:  
  1. Import the upscaled PNG.  
  2. Use the “Image Trace” function with “High Fidelity Photo” preset, then expand.  
  3. Adjust anchor points to clean up any stray pixels, especially around the text.  
  4. Re‑color the artwork using the exact CMYK values from the brand palette.  

The trace step typically reduces the file size from ~4 MB (PNG) to ~800 KB (AI) while keeping the visual integrity intact.

---

## 4. Export for Production  

- **File format**: PDF (press‑ready) with bleed set to 0.125 in.  
- **Color profile**: US Web Coated (SWOP) v2.  
- **Resolution**: 300 dpi, confirmed in the PDF preflight.  

I name the file using a simple numeric system: `Tee_001_v02.pdf`. The version number increments only when a substantive change occurs (e.g., new color scheme or major layout tweak).

---

## 5. Test Print and Iterate  

- Print a single sample on the same fabric supplier’s material.  
- Measure color deviation with a handheld spectrophotometer; aim for ΔE < 2.  
- If the sample shows any loss of detail in the fine lines, I go back to Illustrator and increase the stroke width by 0.5 pt.  

---

## 6. Limitations and Trade‑Off  

The biggest limitation I’ve encountered is **control over text rendering**. AI agents can generate crisp graphics, but they sometimes produce anti‑aliased edges on the lettering, which can look fuzzy after the vector trace. To mitigate this, I always manually redraw the text in Illustrator using the “Type on a Path” tool, ensuring perfect edge sharpness. This adds roughly 10‑15 minutes per design, but it’s a necessary trade‑off for print quality.

---

### Quick Recap (Checklist)  

- ☐ Set canvas to 2000 × 2500 px, 300 dpi, CMYK.  
- ☐ Prompt the AI agent with a concise, style‑specific description.  
- ☐ Upscale the output, then trace and expand in Illustrator.  
- ☐ Apply the brand’s four‑color palette.  
- ☐ Export a press‑ready PDF with bleed and correct color profile.  
- ☐ Print a test sample, verify ΔE < 2, and adjust strokes if needed.  

By sticking to these exact numbers, tools, and steps, the design process stays repeatable, the output meets print specifications, and the only real compromise is the extra manual work required for flawless typography.
