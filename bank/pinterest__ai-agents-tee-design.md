# AI agents tee design

# Designing a T‑Shirt with an AI Agent

I’ve spent the last few months experimenting with a small AI agent that turns a concept sketch into a ready‑to‑print T‑shirt design. Below is a step‑by‑step guide that anyone can follow, whether you’re a designer, a hobbyist, or a small business owner. I’ll share the exact tools, the numbers I used, and the one trade‑off that shows up in every project.

---

## 1. Gather Your Materials

| Item | Why It Matters | How to Use |
|------|----------------|------------|
| **Sketch or concept** | Gives the AI a clear starting point. | Create a rough 200 × 200 px drawing in a program like Procreate or even a paper sketch scanned at 300 dpi. |
| **High‑resolution image of the shirt** | Lets the AI see how the design sits on fabric. | Print a plain white T‑shirt or use a mock‑up template at 1500 × 1500 px. |
| **AI tool** | Generates the final artwork. | I use *Midjourney* (prompting mode) because of its fine‑control text‑to‑image engine. |

---

## 2. Prepare the Prompt

The heart of the process is a clear, detailed prompt. My typical prompt looks like this:

```
Create a vibrant, minimalist illustration of a fox wearing a graduation cap, set against a light blue background. Use flat colors, sharp edges, and a 512 × 512 canvas. Add subtle shading for depth. Format for a T‑shirt print, ensuring the fox occupies about 60 % of the canvas height. Output in PNG with a 300 dpi resolution and a transparent background.
```

**Why 512 × 512?** Midjourney’s default resolution gives enough detail for print while keeping generation time short (≈ 1 minute). If you need a larger canvas, upscale later with a dedicated tool.

---

## 3. Run the Generation

1. **Send the prompt** to Midjourney via Discord or the web interface.  
2. **Select the “–v 5”** flag to use the latest stable version, which handles shading and color blending better.  
3. **Choose a “–q 2”** quality setting to balance speed and detail.  
4. **Wait** for the AI to produce four variants. Pick the one that best matches the concept.

---

## 4. Refine the Design

| Step | Tool | Detail |
|------|------|--------|
| **Crop & Resize** | Photoshop or GIMP | Use the “Image → Canvas Size” to set the final canvas to 1500 × 1500 px, preserving aspect ratio. |
| **Color Check** | Adobe Color | Verify that the palette stays within the Pantone set you plan to print. |
| **Vector Conversion** | Illustrator | Trace the PNG with *Image Trace* (set to “High Fidelity Photo”) to create a clean vector that scales without loss. |
| **Print‑Ready Export** | Illustrator | Export as PDF/X‑4 at 300 dpi, with a 0.1 mm bleed on all sides. |

---

## 5. Test on a Mock‑Up

1. **Insert the design** onto a 3D mock‑up (e.g., Placeit or a custom Blender scene).  
2. **Adjust placement** so the center of gravity feels natural—usually the design sits just below the shirt’s chest line.  
3. **Print a sample** on a plain white cotton shirt to check color fidelity and print quality.

---

## 6. Limitations & Trade‑Off

> **The AI can’t understand brand tone.**  
> If you’re working on a brand with a strict visual identity, you’ll need to manually tweak colors, fonts, or elements after the AI finishes. The prompt can guide the AI, but it won’t replace a brand style guide. This means extra time in Illustrator or Photoshop to enforce consistency.

---

## 7. Final Checklist

- [ ] Concept sketch scanned or digitized.  
- [ ] Prompt drafted and sent to AI.  
- [ ] Best variant selected and refined.  
- [ ] Vector file exported with bleed.  
- [ ] Mock‑up verified.  
- [ ] Physical sample printed and approved.

---

By following these steps, you can turn an idea into a print‑ready T‑shirt design with a fraction of the traditional workflow time. The key is clear prompting and a willingness to do a quick post‑process tweak—once the AI gives you the base, the finishing touches make the difference between a good print and a great one.
