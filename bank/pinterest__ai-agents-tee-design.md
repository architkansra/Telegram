# AI agents tee design

# AI Agent T-Shirt Design

I design AI‑generated tee graphics for an automated online‑earning platform. Below is the exact workflow I follow, the tools I use, and the trade‑off I accept.

## 1. Define the concept  
I start with a short, concrete brief. For example: “minimalist mountain silhouette with a bold sans‑serif quote about perseverance.” The brief includes the exact color palette (e.g., deep navy #0A1F44, accent gold #D4AF37) and the intended print size (8 × 8 inches).

## 2. Choose the generation tool  
I use **Stable Diffusion 2.1** with the “anime‑v5” checkpoint because it balances detail and line clarity. I set the resolution to **1024 × 1024 px** to give enough pixel density for a 300 DPI print file.

## 3. Prompt engineering  
I craft a prompt that includes:  
- Subject (“mountain silhouette”)  
- Style (“minimalist line art”)  
- Color constraints (“navy background, gold text”)  
- Composition (“centered, 30% negative space”)  

The final prompt looks like:  

```
minimalist line art of a mountain silhouette, navy background, gold bold sans-serif quote about perseverance, centered composition, 30% negative space, high contrast, 1024x1024
```

I run **5 variations** in a single batch, which gives me a quick spread of options without extra time.

## 4. Select the best candidate  
I open the five PNG outputs in **Affinity Photo** and rate each on two criteria:  
1. **Line clarity** (0–10)  
2. **Color fidelity** (0–10)  

The highest combined score (usually 16–18) becomes the base design. I note the exact seed number (e.g., “seed 421739”) so I can reproduce the exact image later.

## 5. Refine in Photoshop  
I import the chosen PNG into **Adobe Photoshop**. Steps:  

1. **Resize** to 2400 × 2400 px (300 DPI for 8 × 8 in).  
2. **Adjust levels** to sharpen the black lines (increase contrast by 15%).  
3. **Add a subtle texture** (5% grain) to avoid a flat digital look.  
4. **Export** as PNG with a transparent background and embed the ICC profile for sRGB.

## 6. Prepare for print  
The final file is saved as **“design_v421739.png”** and uploaded to the print‑on‑demand system. I double‑check that the file size is under 5 MB and that the transparent background aligns with the product’s template.

## 7. Publish and monitor  
I publish the listing with the exact product description and let the platform handle the rest. Occasionally I revisit the design after a week to see if any customer feedback suggests a tweak (e.g., adjusting text size).

---

### Honest limitation / trade‑off  
The biggest trade‑off is **post‑generation cleanup**. Even with a high‑scoring seed, the AI may produce subtle artifacts — stray pixels or uneven line weight — that require manual touch‑ups in Photoshop. This adds roughly **30 minutes** of work per design, which can slow the overall throughput of the automated system. I accept this because the time saved on concept ideation and rapid iteration outweighs the occasional manual refinement.
