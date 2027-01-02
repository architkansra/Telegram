# AI agents tee design

## AI Agents Tee Design  

I have been designing tee graphics with AI agents for the past few months, and the workflow feels reliable enough to serve as a backup whenever needed. Below is the exact process I follow, with the tools, numbers, and steps that keep the output consistent.  

### 1. Pick the AI agent  
I start with **Stable Diffusion 2.1** running on a local GPU. The model delivers fast generation (under 30 seconds per image) and lets me control the seed value for reproducibility.  

### 2. Define the visual concept  
I write a short brief that includes:  
- **Theme**: e.g., “minimalist mountain silhouette with a single line‑art sun”.  
- **Style**: “flat vector, high contrast, 2‑tone palette”.  
- **Output specs**: “1080 × 1080 px, transparent background, PNG”.  

### 3. Craft the prompt  
My prompt template looks like this:  

```
minimalist mountain silhouette, single line sun, flat vector style, high contrast, two‑tone palette, 1080x1080px, transparent background, PNG
```  

I add “--seed 12345” to lock the randomness, and “--steps 30” to ensure enough detail without over‑processing.  

### 4. Generate variations  
I run **five** variations in one batch. The average generation time is **2 minutes** for the whole set. I keep the seed the same for all five images, only changing the “--cfg” value to explore stylistic differences.  

### 5. Select and refine  
From the five outputs I pick the one with the cleanest line work. Then I open the PNG in **Adobe Photoshop**:  
- Adjust the hue/saturation to match my brand colors (usually a shift of ±10 % on the primary hue).  
- Add the brand name using **Montserrat Bold**, sized to 15 % of the canvas width.  
- Export the final file as a PNG with a transparent background.  

The refinement step takes about **15 minutes** per design.  

### 6. Upload to print‑on‑demand  
I upload the PNG to the print‑on‑demand platform, set the tee size to “unisex medium”, and let the system handle the rest.  

### Honest limitation  
The AI sometimes struggles with **exact lettering** — the text can appear slightly distorted if the prompt does not explicitly request “clear, crisp text”. In those cases I must manually edit the text layer in Photoshop, which adds an extra step and can delay the final upload.  

Overall, this workflow delivers a market‑ready tee design in under an hour from concept to final file, while keeping the process fully repeatable.
