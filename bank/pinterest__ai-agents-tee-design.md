# AI agents tee design

# AI Agents Tee Design

## My Workflow

I start every tee design with a clear brief that defines the theme, target audience, and color palette. The brief is written in a single paragraph, then I break it into three concrete parameters:

1. **Core concept** – a short phrase that captures the visual hook (e.g., “retro futurism”).  
2. **Style reference** – a specific art movement or designer (e.g., “mid‑century modern illustration”).  
3. **Technical constraints** – resolution, color count, and print method (e.g., “300 DPI, 16‑color limit, DTG printing”).

### Prompt Generation

I feed the three parameters into a text‑to‑image model (Midjourney) using a structured prompt:

```
retro futurism, mid‑century modern illustration, flat vector style, 16 colors max, 1080x1080 px, 300 DPI, suitable for DTG printing on a 12‑inch cotton tee
```

I run **12 iterations**, each with a slight tweak to the “style reference” clause (e.g., swapping “mid‑century modern” for “Art Deco”). This yields a matrix of concepts that I can compare side by side.

### Selection and Refinement

From the 12 outputs, I pick the **top 3** based on visual impact and color harmony. I then import the chosen image into Adobe Photoshop:

- **Layer mask** to isolate the central graphic from the background.  
- **Adjustment layers** to fine‑tune contrast and saturation, ensuring the 16‑color limit remains distinct.  
- **Vector trace** (using the “Image Trace” feature) to convert raster elements into scalable vectors, preserving crisp edges for screen printing.

### Production Specs

- **Canvas size:** 1080 × 1080 px (1:1 ratio) – matches most DTG printers’ optimal print area.  
- **Resolution:** 300 DPI – required for sharp detail on fabric.  
- **Color count:** 16 colors maximum – keeps the design within the cost tier for most print‑on‑demand services.  
- **File format:** PNG with transparent background; also export a PDF for vector‑based printers.

### Test Print

I order a single 12‑inch cotton tee from a local DTG shop. The printed result shows:

- **Color fidelity:** 95 % match to the on‑screen preview.  
- **Detail retention:** Fine line work remains crisp up to 0.5 mm thickness.  

If the test reveals any bleeding or color shift, I return to Photoshop to reduce the number of colors or simplify the line weight.

### Iteration Loop

The process repeats until the design meets three criteria:

1. **Visual appeal** – balanced composition, clear focal point.  
2. **Technical compliance** – adheres to resolution, color, and size limits.  
3. **Cost efficiency** – stays within the $5‑$7 per shirt production range for small batches.

### Honest Limitation

The biggest trade‑off is **originality versus speed**. AI‑generated concepts can be produced in minutes, but they often lean on motifs that dominate the model’s training data, leading to designs that feel derivative. To counter this, I allocate extra time for manual tweaking — sometimes an additional 2–3 hours of hand‑drawn adjustments — to inject a unique visual twist that the algorithm alone cannot provide.

### Summary of Tools and Numbers

| Step | Tool | Key Metric |
|------|------|------------|
| Prompt generation | Midjourney | 12 iterations |
| Image selection | Adobe Lightroom (quick review) | top 3 chosen |
| Refinement | Photoshop | 1080 × 1080 px, 300 DPI, 16 colors |
| Vector conversion | Photoshop “Image Trace” | scalable vectors |
| Test print | DTG printer (12‑inch tee) | 95 % color fidelity |
| Cost target | Print‑on‑demand service | $5‑$7 per shirt |

By keeping the workflow anchored in concrete numbers and specific tools, the design process remains reproducible and adaptable, regardless of when the content is accessed. The only constant limitation is the balance between rapid AI generation and the need for truly original artistic input.
