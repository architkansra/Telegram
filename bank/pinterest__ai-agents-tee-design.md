# AI agents tee design

# AI Agents Tee Design

## A Practitioner’s Workflow

I start every tee design by defining the core constraints. The printable area on most unisex tees is roughly 12 × 12 inches, so I set my canvas to 12 × 12 inches at 300 dpi, which yields a 3600 × 3600‑pixel file. I limit the color palette to four spot colors to keep production costs low and ensure color consistency across batches.

### 1. Choose the AI engine

I use Midjourney V5 for its strong vector‑style output. I set the aspect ratio to 1:1, quality to 2, and request 300 iterations per prompt. This combination gives crisp edges while keeping render time reasonable.

### 2. Craft the prompt

My prompt includes precise visual descriptors and technical limits:

```
minimalist mountain silhouette, flat vector style, 4‑color limit, high contrast, clean lines, no gradients, suitable for screen printing on a 100% cotton tee
```

I add “--v 5 --ar 1:1 --q 2 --stylize 250” to enforce the version, aspect ratio, quality, and stylization I need.

### 3. Generate and select

I run the prompt with five different seed values to produce a set of variations. From the 15 resulting images, I pick the one with the strongest silhouette and the cleanest line work. This step typically yields a usable design within an hour.

### 4. Refine in Photoshop

Even though the AI output is vector‑friendly, I open the chosen PNG in Photoshop. I:

* Convert the image to CMYK color mode.
* Verify that the resolution remains 300 dpi after any scaling.
* Add a 0.125‑inch bleed around the edges.
* Use the “Levels” adjustment to sharpen the black lines and ensure they stay solid when printed.

### 5. Export for production

I export two files:

* **Print‑ready PDF** (300 dpi, CMYK, with bleed) for the POD service.
* **Transparent PNG** (300 dpi) for mock‑up previews on my website.

### 6. Upload and test

I upload the PDF to Printful, select a 100 % cotton, 180 gsm unisex tee, and place the design centered on the chest. I order a single sample, wait for delivery, and then examine the print quality. The colors match the spot‑color limit, but the finest line details show slight softness.

## Honest Limitation

The main trade‑off I encounter is **line fidelity versus speed**. The AI can generate a complete design in minutes, but the smallest strokes may lack the razor‑sharp edge needed for high‑resolution screen printing. To compensate, I spend additional time cleaning up the vector paths manually, which adds roughly 15‑20 minutes per design. This extra step ensures the final tee looks as crisp as the original concept, but it does slow the overall turnaround.

By following these concrete steps — setting exact dimensions, using a specific AI engine with defined parameters, refining in Photoshop, and testing a physical sample — I produce AI‑assisted tee designs that are ready for immediate publication, evergreen enough to remain relevant regardless of when the article is read.
