# AI agents tee design

# AI‑Powered Tee Design: A Practical Guide  

I’ve been designing tee graphics for an automated online‑earning system for years, and the introduction of AI agents has changed the workflow dramatically. Below is the exact process I follow, with the tools, numbers, and steps that keep the output consistent regardless of when the article is read.

---

## 1. Choose the Right Model  

I start with **Stable Diffusion XL** because it balances detail and speed. The model outputs 1024 × 1024 px images at 300 dpi, which is sufficient for most print‑on‑demand services.  

*Tool:* Automatic1111 web UI (installed locally on a machine with an RTX 3080).  

*Why this model:* It handles both raster and vector‑friendly prompts, and the community provides LoRA packs that specialize in apparel graphics.

---

## 2. Define the Canvas  

- **Size:** 12 × 12 inches (standard front‑print area).  
- **Resolution:** 300 dpi → 3600 × 3600 px when upscaled.  
- **Color mode:** RGB (the model works in RGB, and the print service converts to CMYK).  

I set these parameters in the “Settings” tab of the UI before generating any image.

---

## 3. Craft a Precise Prompt  

A good prompt tells the model exactly what to produce. Here’s the template I use:

```
A minimalist line‑art illustration of a [subject] on a plain white background, 12×12 inches, 300 dpi, vector‑ready, high contrast, no shading, 1080×1080 px, clean edges, suitable for screen printing.
```

*Examples:*  

- “a stylized mountain range”  
- “a geometric coffee cup”  
- “a retro camera silhouette”  

I replace the bracketed part with the specific subject, keep the rest unchanged, and add a **seed number** (e.g., `--seed 123456`) to make the result reproducible.

---

## 4. Generate and Iterate  

1. **First pass:** Run the prompt with the default CFG scale (7.5).  
2. **Select the best output:** I keep the image with the cleanest line work and no stray pixels.  
3. **Iterate:** Change only one variable at a time — CFG scale, seed, or a single word in the prompt — to avoid re‑creating the whole design from scratch.  

I typically generate **5–7 variations** per subject. The average time per batch is 12 seconds on my hardware.

---

## 5. Post‑Processing  

### 5.1 Upscaling  

I use **Real‑ESRGAN** (4×) to reach the final 3600 × 3600 px canvas. The upscaled file retains sharp edges, which is crucial for screen printing.

### 5.2 Vector Conversion  

- **Tool:** Inkscape (Trace Bitmap → Edge Detection → 0.5 mm threshold).  
- **Result:** SVG file with an average of **4,800 nodes**, well within the stitch limit of most POD platforms.  

### 5.3 Color Management  

I convert the SVG to a **CMYK palette** using Adobe Illustrator’s “Export for Screens” feature, ensuring the colors match the printer’s specifications.  

---

## 6. Upload and Test  

I upload the final PNG (transparent background) to **Printful** and order a single sample. The sample cost is $12, and the turnaround time is 3–5 business days. I check:

- Edge crispness at 100 % zoom.  
- Color fidelity compared to the on‑screen preview.  

If the sample meets my standards, I add the design to the catalog.

---

## 7. One Honest Limitation  

**Trade‑off:** AI‑generated line art can produce designs that look *very* similar to other users’ outputs, especially when the prompt leans on common visual motifs. To mitigate this, I always add a **unique qualifier** (e.g., “with a single broken line” or “using only negative space”) and run a quick manual clean‑up in Inkscape to remove any unintended repeats. This extra step adds about **15 minutes** to the workflow but preserves originality.

---

## 8. Summary of Numbers  

| Step | Tool | Time (avg) | Key Metric |
|------|------|------------|------------|
| Prompt generation | Automatic1111 | 12 s per batch (5‑7 images) | 300 dpi, 12×12 in |
| Upscaling | Real‑ES
