# AI agents tee design

## AI Agent‑Generated Tee Design: A Practical Guide

I create tee designs by directing AI agents to generate vector‑ready concepts that I refine for print.

**Step 1 – Choose a generative model**  
I use Stable Diffusion XL through the Automatic1111 web UI because it runs locally and lets me control every parameter. Midjourney V5 and DALL·E 3 are viable alternatives, but I stay with SDXL for full ownership of the output files.

**Step 2 – Define canvas specifications**  
I set the generation size to 1024 × 1024 pixels at 300 dpi, which matches the typical print resolution for a standard adult tee. The file is saved as a PNG with an alpha channel so the design can be placed on any shirt color.

**Step 3 – Craft a precise prompt**  
My prompt reads:  
`minimalist mountain silhouette, bold lines, flat colors, vector style, high contrast, no gradients, suitable for screen printing on a white cotton tee`  

I keep the wording short and avoid vague adjectives; the AI responds better to concrete visual cues.

**Step 4 – Set generation parameters**  
- CFG scale: 7  
- Inference steps: 30  
- Sampler: Euler a  

These settings balance fidelity to the prompt with enough creativity to produce a unique shape.

**Step 5 – Run the generation**  
I click “Generate” and wait for the output. The resulting PNG is immediately downloadable and can be opened in Illustrator for further vector conversion.

**Step 6 – Convert to vector**  
I import the PNG into Adobe Illustrator and use the “Image Trace” function with the “High Fidelity Photo” preset. I adjust the threshold until the silhouette snaps cleanly to vector paths, then simplify the paths to reduce point count while preserving the shape.

**Step 7 – Prepare for print**  
I export the final artwork as an EPS file, set the color mode to CMYK, and add a 0.125 in bleed around the edges. The file is then sent to the screen‑printing vendor.

**One honest limitation**  
The trade‑off is that AI‑generated artwork may inadvertently incorporate copyrighted motifs or trademarked elements. Even with a well‑crafted prompt, the model can blend existing styles, so I always run a manual review and, when needed, redraw or modify parts of the design to ensure originality and legal safety.

By following these concrete steps, I consistently produce tee designs that are ready for production without relying on manual sketching from scratch. The process is repeatable, scalable, and adapts to any thematic concept you wish to explore.
