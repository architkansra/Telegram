# AI agents tee design

## AI Agents Tee Design

I design AI‑generated tee graphics for an automated online‑earning system. Below is the full workflow I follow, written as a ready‑to‑publish guide.

### 1. Define the Concept  
I start by writing a short brief that specifies the theme, target audience, and core visual elements. Example brief: “Minimalist mountain silhouette with a bold teal accent, aimed at outdoor enthusiasts.”

### 2. Craft the Prompt  
I build a detailed prompt that includes style, color palette, and composition. A typical prompt looks like:

```
minimalist mountain silhouette, bold teal accent, flat vector style, high contrast, clean lines, no background, suitable for screen printing on a black cotton tee
```

I keep the prompt under 25 words to stay focused and avoid ambiguous terms.

### 3. Choose the AI Agent  
I use **Stable Diffusion XL** via the **Automatic1111** web UI. The model runs on a dedicated GPU instance with 16 GB VRAM. For faster turnaround I enable the “Turbo” sampler, which completes a 512×512 generation in about 22 seconds.

### 4. Set Canvas Size and Resolution  
The printable area on most POD platforms is 10 × 10 inches at 300 DPI. I calculate the pixel dimensions:

```
10 in × 300 DPI = 3000 px
```

I therefore set the generation size to 3000 × 3000 px, which gives enough detail for scaling without pixelation.

### 5. Generate the Image  
I run the prompt with these settings:

- Sampler: Euler a  
- Steps: 30  
- CFG scale: 7  
- Seed: 123456 (fixed for reproducibility)

The output is a 3000 × 3000 px PNG with a transparent background.

### 6. Upscale if Needed  
If the initial output shows jagged edges, I upscale it using **Topaz Gigapixel AI** with a 2× factor. This adds roughly 0.5 seconds per image and preserves edge sharpness.

### 7. Post‑Processing in Photoshop  
I open the upscaled PNG in **Adobe Photoshop**:

- Convert the color mode from RGB to **CMYK** to preview print colors accurately.  
- Adjust the teal accent using a selective color layer to ensure it stays within the printable gamut.  
- Remove any stray pixels or unintended artifacts with the clone stamp tool.  

This step typically takes 3–5 minutes per design.

### 8. Export for POD  
I export the final file as a **PNG‑24** with a transparent background, named `<design‑name>.png`. The file size stays under 2 MB, which meets the upload limits of most POD services.

### 9. Upload and Mockup  
I upload the PNG to the **Printful** dashboard, select a black 100% cotton tee, and generate a mockup. The mockup preview confirms placement and size before I publish the listing.

### 10. Pricing and Royalty  
I set the base cost at $8.00 per tee and aim for a $12.00 retail price, yielding a $4.00 profit per sale. The AI‑generation cost is roughly $0.02 per image when using the GPU instance, so the overall margin remains healthy.

### Honest Limitation  
The AI sometimes introduces subtle color shifts
