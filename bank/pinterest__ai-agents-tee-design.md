# AI agents tee design

# AI Agents Tee Design

I begin with a 4500 × 4500 pixel canvas at 300 DPI, which yields a 15‑inch square print area suitable for both raster and vector export.  
I use Adobe Illustrator for all vector work and Adobe Photoshop for raster tweaks.  
My color palette is limited to three Pantone shades: 186 C (vivid red), 2995 C (deep blue), and 7406 C (bright yellow).  

**Step 1 – Concept framing**  
I write a one‑sentence description of the AI agent personality, for example “a friendly robot with expressive eyes.”  
I list key visual traits: round body, antenna, smile, and a subtle circuit pattern.  

**Step 2 – Reference gathering**  
I collect five vector silhouettes of robots from open‑source libraries and three photographic close‑ups of metallic textures.  

**Step 3 – Base illustration**  
In Illustrator I draw the robot’s silhouette using the Pen tool, keeping the path count under 120 nodes to maintain editability.  
I apply a 2 pt stroke for the outline and fill with the red Pantone shade.  

**Step 4 – AI‑assisted detailing**  
I feed the vector outline into Stable Diffusion XL with the “cute cartoon” LoRA, set the CFG scale to 7, and run 30 diffusion steps.  
The output is a 2048 × 2048 pixel PNG that I import into Photoshop.  

**Step 5 – Manual refinement**  
I mask out background elements that the model added, such as extra gears or clouds, using the Quick Selection tool.  
I adjust the hue of the blue shade to match the red accent, ensuring a harmonious three‑color scheme.  

**Step 6 – Export preparation**  
I export the final raster as a PNG at 300 DPI for print‑on‑demand services.  
I also save the vector version as an SVG, preserving the original paths for size scaling.  

**Step 7 – Quality check**  
I inspect the print‑ready file on a calibrated monitor, confirming that the smallest detail (0.5 mm line width) remains crisp at the maximum print size.  

**Limitation**  
The trade‑off is that the AI often inserts unwanted background details, requiring manual masking that adds roughly 15 % more editing time compared to a fully hand‑drawn design.  

This workflow delivers a reproducible, high‑resolution tee design that can be deployed immediately for print‑on‑demand platforms or integrated into an automated online‑earning system.
