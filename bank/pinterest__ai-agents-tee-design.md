# AI agents tee design

# AI Agents Tee Design

I begin by collecting a curated set of reference images that capture the style I want for the tee. The collection typically contains 15–20 high‑resolution photos, each saved at 3000 × 3000 px to preserve detail when scaled.

Next, I craft a prompt for the AI agent. I specify the central subject, color palette, and composition constraints. A typical prompt reads:

```
A minimalist line‑art illustration of a stylized mountain range, limited to three shades of teal, centered on a white background, 12 × 12 inches, 300 dpi.
```

I feed the prompt to a text‑to‑image model such as Stable Diffusion XL, setting the guidance scale to 7.5 and the number of inference steps to 50. I run 5 variations for each prompt, resulting in 250 candidate images per design cycle.

After generation, I import the best‑looking PNG files into Photoshop. I use the “Select Subject” tool to isolate the illustration from any background artifacts, then apply a layer mask to fine‑tune edges. To ensure print readiness, I resize the canvas to 12 × 12 inches at 300 dpi, which yields a 3600 × 3600 px file. I verify that the color mode is set to CMYK and that the file size stays under 15 MB for smooth upload to the print‑on‑demand platform.

I then create a mockup by placing the PNG onto a blank tee template in a design tool like Placeit. I adjust the placement to achieve a 2‑inch margin on all sides, and I export the final mockup as a JPEG at 150 dpi for preview purposes.

**Concrete steps summary**
1. Gather 15–20 reference images (3000 × 3000 px).  
2. Write a precise prompt (subject, palette, size, DPI).  
3. Generate 5 variations per prompt with Stable Diffusion XL (guidance 7.5, steps 50).  
4. Select 5–7 top candidates; import into Photoshop.  
5. Use “Select Subject” and layer masks for clean edges.  
6. Resize to 12 × 12 inches, 300 dpi, CMYK; keep file <15 MB.  
7. Mockup on a tee template, set 2‑inch margins, export preview JPEG.

I have found that the most reliable workflow balances automated generation with manual refinement. The trade‑off is speed versus detail: the AI can produce a complete image in seconds, but fine‑tuning edges and color balance often requires 30–45 minutes of hands‑on work per design. This slower, meticulous approach yields a cleaner print and reduces the need for costly re‑runs.

Overall, the process delivers a repeatable, high‑quality tee design that can be deployed at any time without reliance on fleeting trends or temporal cues.
