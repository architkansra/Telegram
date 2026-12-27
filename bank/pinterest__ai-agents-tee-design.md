# AI agents tee design

# AI Agents Tee Design

I start by sketching the concept on paper, then translate it into a digital prompt that an AI image generator can interpret. For a standard 12 × 12 inch print, I create a 3000 × 3000 pixel canvas at 300 DPI in Photoshop, which gives enough resolution for crisp detail on fabric.

**Step 1 – Define the visual goal**  
I write a concise brief that specifies subject, style, color palette, and any brand elements. For example: “minimalist mountain silhouette, muted teal and charcoal, vector‑style line art, no text.”

**Step 2 – Craft the prompt**  
I use a prompt that includes the brief plus technical modifiers:  
`mountain silhouette, minimalist line art, muted teal and charcoal, vector style, high contrast, 3000x3000px, 300 DPI, clean edges`  

**Step 3 – Generate with the AI agent**  
I run the prompt through Stable Diffusion XL, setting the sampler to Euler a and the steps to 50. I let the model produce four variations, each with a different seed, to explore compositional differences.

**Step 4 – Select and upscale**  
From the four outputs, I pick the one with the strongest silhouette and the cleanest edges. I then upscale it using Topaz Gigapixel AI, targeting a 2× increase to reach 6000 × 6000 px while preserving edge sharpness.

**Step 5 – Refine in Photoshop**  
I import the upscaled image and perform the following edits:  
- Adjust contrast to 15 % and brightness to –10 % for better fabric contrast.  
- Apply a subtle color balance shift toward teal to match the brand palette.  
- Convert the layer to a smart object, then use the “Filter → Sharpen → Unsharp Mask” with a radius of 1.0 px and amount of 80 % to enhance line definition.  
- Save the final file as a PNG with a transparent background at 300 DPI.

**Step 6 – Prepare for print**  
I export the PNG to a 12 × 12 inch artboard in the print‑ready PDF template supplied by the t‑shirt manufacturer. The file size stays under 15 MB, meeting their upload limits.

### Honest limitation / trade‑off
The main trade‑off is the need for manual refinement. While the AI can generate a clean silhouette quickly, it often produces subtle artifacts — such as uneven line weight or stray pixels — that require hands‑on tweaking in Photoshop. This extra step adds roughly 30–45 minutes of work per design, but it ensures the final print meets the high‑quality standards required for retail.
