# AI agents tee design

## AI Agents Tee Design

I begin by selecting a generative AI agent that can produce high‑resolution graphics suitable for screen printing. My typical workflow uses Stable Diffusion XL, but Midjourney and DALL·E 3 work equally well.

**1. Set the canvas**  
I create a 512 × 512 pixel canvas at 300 DPI. This resolution translates to a 4000 × 4000 pixel file when upscaled, giving enough detail for a 12 × 12 inch print without pixelation.

**2. Craft the prompt**  
The prompt is deliberately specific to avoid vague results:  
```
"minimalist pine tree silhouette, bold black outline, three solid colors (forest green, sky blue, sunrise orange), flat 2D style, no shading, suitable for screen printing on a cotton tee"
```  
I include the color count and the intended printing method because the agent interprets those constraints directly.

**3. Configure the generation parameters**  
- Steps: 30  
- CFG scale: 7  
- Seed: 12345 (kept for reproducibility)  

These settings balance detail and speed, yielding a clean silhouette with crisp edges.

**4. Generate and export**  
After the agent finishes, I download the PNG with a transparent background. The file size is roughly 2 MB, which is manageable for further editing.

**5. Refine in vector software**  
I import the PNG into Adobe Illustrator and run the “Image Trace” function set to “High Fidelity Photo.” I then adjust the traced paths to simplify any overly complex curves that could cause banding on the shirt. The final vector file is saved as an AI file and also exported as an SVG for scalability.

**6. Test the design**  
I print a single shirt using a local screen‑printing service. The colors shift slightly from RGB to CMYK, so I tweak the palette in Illustrator, matching the CMYK values to the printed result.

### Honest limitation  
The AI often adds subtle texture or shading that looks great on a digital canvas but loses definition when the image is reduced to a small chest print. To counteract this, I manually simplify the silhouette, removing fine details that would blur at smaller sizes. This extra manual step adds time to the process.

### Trade‑off  
Spending additional hours refining the vector paths improves the design’s scalability and ensures consistent quality across different shirt sizes, but it delays the final delivery. Balancing the level of automation with manual polishing is the key trade‑off in this workflow.
