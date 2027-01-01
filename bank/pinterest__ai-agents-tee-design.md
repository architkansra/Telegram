# AI agents tee design

## AI Agents Tee Design

I create tee designs by collaborating with AI agents, turning abstract ideas into printable artwork. The workflow is broken into six concrete steps, each with specific tools, settings, and measurable actions.

### 1. Define the concept and constraints  
I start by listing the core theme, target audience, and visual limits. Typical constraints include:  
- **Theme**: 3‑5 keyword phrases (e.g., “retro futurism”, “mountain silhouette”, “minimalist line art”).  
- **Color palette**: 2‑4 hex codes (e.g., #1A1A1A, #E63946, #F1FAEE).  
- **Size**: 1024 × 1024 px canvas, which matches the default output of most text‑to‑image models.

### 2. Choose the AI engine and set parameters  
I use Midjourney for its stylistic versatility, but Stable Diffusion works equally well. My typical settings are:  
- **Resolution**: 1024 × 1024 px (or 2048 × 2048 px for higher detail).  
- **CFG scale**: 7, balancing prompt adherence with creativity.  
- **Steps**: 50, ensuring enough iterations for clean edges.  
- **Aspect ratio**: 1:1 for square designs that fit most tee templates.

### 3. Craft and iterate the prompt  
I write a prompt that merges the theme with the palette, for example:  
```
"retro futurism mountain silhouette, minimalist line art, #1A1A1A background, #E63946 accent, #F1FAEE highlight, clean vector style, 1024x1024"
```
I run the prompt, review the four generated variations, and select the one closest to the vision. Then I tweak one element at a time — changing “silhouette” to “contour”, adjusting the CFG scale to 8 for sharper edges, or adding “sunset gradient” to the description. Each iteration produces a new set of images, and I keep the best result.

### 4. Refine the image  
The raw output often needs post‑processing:  
- **Upscaling**: I run the chosen image through Gigapixel AI at 2×, preserving detail while reaching 2048 × 2048 px.  
- **Color correction**: In Photoshop, I convert the file to CMYK, adjust the hue/saturation of the accent color to match the printed output, and add a subtle drop shadow for depth.  
- **Transparency**: I remove the background, leaving a transparent PNG that aligns with standard POD (print‑on‑demand) requirements.

### 5. Prepare the file for printing  
I verify the final file meets these specs:  
- **Resolution**: 300 dpi (the upscaled image already satisfies this).  
- **Color mode**: CMYK, ensuring accurate shirt dye colors.  
- **File format**: PNG with a transparent background, named “design_final.png”.

### 6. Upload and position on the POD platform  
I use Printful as my POD partner. The steps are:  
- Log into the dashboard, select “Unisex Tee” as the product.  
- Upload “design_final.png”, center it 2 inches from the collar, and set the size to 10 × 12 inches.  
- Run the automatic mockup preview, make a manual adjustment if the design drifts, then save the product configuration.

### Honest limitation  
A trade‑off I accept is that AI‑generated colors can shift between screen and print, especially for saturated reds. To mitigate this, I always perform a manual color tweak in Photoshop, which adds roughly 15‑20 minutes of post‑processing per design. This extra step guarantees the final tee looks as intended on fabric, even though it slows the overall turnaround.
