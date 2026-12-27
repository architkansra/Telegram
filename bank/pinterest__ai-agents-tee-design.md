# AI agents tee design

# AI Agent‑Powered T‑Shirt Design Workflow  

I have been designing t‑shirts for an automated online‑earning platform for several years, and I rely on AI agents to accelerate the creative phase while keeping the final artwork print‑ready. Below is the exact workflow I follow, broken into concrete steps, the tools I use, and a single limitation I have learned to accept.

---

## 1. Define the Concept  

I start with a handwritten sketch on a 5 × 7 in. sheet of paper. The sketch captures the core silhouette, the focal element, and any text that will appear on the shirt. I keep the concept simple enough that the AI can interpret it without ambiguity.

---

## 2. Choose the Generation Engine  

For the image generation I use **Stable Diffusion 2.1** via the **Automatic1111** web UI. I have found this combination gives me full control over prompt length, seed selection, and output resolution.

- **Prompt length:** 120–150 characters (including commas) – long enough to convey details but short enough for the model to stay focused.  
- **Resolution:** 1024 × 1024 pixels (default). I upscale to 2048 × 2048 using the **ESRGAN** upscaler before vector conversion.  
- **Sampling steps:** 30 – this yields a clean balance between detail and artifact reduction.  

I keep the seed constant for a given concept; changing the seed only when I want a fresh variation.

---

## 3. Write the Prompt  

I craft the prompt using the following structure:

```
[subject], [key visual elements], [style], [color palette], [background], [output format]
```

Example (for a nature‑themed tee):

```
"a stylized pine tree, minimal line art, monochrome black, subtle watercolor wash, plain white background, vector‑ready"
```

I always include the phrase “vector‑ready” to signal the model to avoid heavy gradients that complicate later tracing.

---

## 4. Generate and Iterate  

I run **5 iterations** per prompt, keeping the same seed. After each batch I:

1. Review the images for composition balance.  
2. Select the two strongest candidates.  
3. Re‑run each candidate with a modified prompt (e.g., “add subtle texture to bark” or “reduce background contrast”).  

This iterative loop typically produces a final image that matches the original sketch within two rounds.

---

## 5. Convert to Vector  

The raster image is imported into **Adobe Illustrator**. I use the **Image Trace** feature with the following settings:

- **Mode:** Black and White Logo  
- **Threshold:** 128  
- **Paths:** 75%  
- **Corners:** 50%  
- **Noise:** 2 pixels  

The resulting vector file is saved as an **AI** document and also exported as an **SVG** for backup. I verify that all text elements are outlined (Ctrl+Shift+O) to avoid font licensing issues.

---

## 6. Prepare for Print  

Before uploading to the print‑on‑demand service, I perform these checks:

- **Color mode:** Convert to **CMYK** using the service’s provided profile.  
- **Resolution:** Confirm 300 DPI after any final scaling.  
- **Bleed:** Add a 0.125 in. bleed around the outer edge of the artwork.  
- **File format:** Export a **PDF/X‑1a** file, which is the most widely accepted format for apparel printing.

---

## 7. Upload and Test  

I upload the PDF to the platform’s mock‑up generator, view the shirt from multiple angles, and order a single sample. The sample helps me confirm that line thickness remains legible after dye sublimation and that the color palette translates correctly to the fabric.

---

## Honest Limitation  

The AI tends to simplify intricate line work, especially when the prompt emphasizes “minimal” or “clean” aesthetics. While this reduces file complexity, it can sacrifice fine details such as texture in foliage or subtle shading in a portrait. I mitigate this by adding “high detail” or “intricate texture” to the prompt and by manually refining the vector trace in Illustrator. The trade‑off is a slightly longer iteration cycle, but the final print quality remains consistent.

---

### Summary of Tools and Numbers  

| Step | Tool | Key Parameter |
|------|------|----------------|
| Concept sketch | Paper, pen
