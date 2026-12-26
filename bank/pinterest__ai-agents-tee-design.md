# AI agents tee design

## AI Agents Tee Design

I have been designing tee graphics for AI agents for several years, balancing artistic vision with the constraints of an automated online‑earning platform. The workflow below reflects the concrete tools, exact dimensions, and measurable steps I use, and it remains valid regardless of when the article is read.

### Define the brief with precise parameters  
- **Silhouette**: decide whether the agent will be represented as a stylized robot, a data‑stream figure, or an abstract symbol.  
- **Style**: choose flat vector, minimal line art, or detailed illustration.  
- **Color palette**: limit to 3–5 solid colors for print‑friendly contrast.  
- **Canvas size**: set the working file to 3000 × 3000 px at 300 dpi, which yields a 10 × 10 inch print at high resolution.  
- **File format**: plan to export a PNG with a transparent background for easy placement on apparel mockups.

### Collect reference material  
- Gather 10–15 high‑resolution images from public‑domain archives or royalty‑free libraries that match the chosen silhouette and style.  
- Organize the references in a dedicated folder; name each file with a short descriptor (e.g., “robot‑outline‑01.png”).

### Craft the prompt with exact specifications  
- **Midjourney example**: “AI agent silhouette, flat vector style, solid teal and charcoal colors, 3000x3000px, transparent background, high contrast, minimal shading --ar 1:1 --v 5 --q 2”.  
- **Stable Diffusion example**: set sampler to “k_euler a”, steps to 50, CFG scale to 7, width = 3000, height = 3000, prompt “AI agent silhouette, flat vector, teal and charcoal, transparent background”.  

### Generate and iterate  
- Run the prompt in batches of five variations.  
- Evaluate each output for line clarity, color balance, and recognizability of the agent.  
- Keep the two strongest candidates and note the specific parameter tweaks that improved them (e.g., increased CFG scale from 5 to 7, added “sharp edges” to the prompt).  
- Perform 5–7 iterations total; each render typically takes 10–15 minutes on a mid‑range GPU.

### Refine in a raster editor  
- Open the chosen PNG in Photoshop (or Affinity Photo).  
- Use the pen tool to trace any jagged edges, ensuring crisp 1‑pixel lines.  
- Apply a subtle inner shadow (0.5 px, 10 % opacity) only if the design benefits from depth; avoid heavy gradients that complicate printing.  
- Export the final file as PNG‑24 with transparency, confirming the dimensions remain 3000 × 3000 px.

### Test the design on a mockup  
- Place the PNG onto a 12 × 12 inch mockup at 300 dpi.  
- Verify that colors stay true and that the transparent background aligns cleanly with the garment’s shape.  
- Adjust hue or contrast if the print preview shows banding or loss of detail.

### Honest limitation / trade‑off  
The primary trade‑off is the time required for fine‑tuning vector‑level details versus the speed of generating raw AI outputs. High‑detail refinements can extend the overall workflow by several hours, while a faster, less‑refined render may require additional manual correction later.
