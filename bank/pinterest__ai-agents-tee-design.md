# AI agents tee design

# AI Agents Tee Design

I begin by collecting a small library of reference images that capture the style I want for the tee. The files are saved at 500 px width and organized in a dedicated folder on my computer.

**Step 1 – Prompt creation**  
I write a concise prompt for the AI agent, specifying the subject, color palette, and composition. Example: “minimalist mountain silhouette, teal and charcoal, centered, vector‑ready”. I limit the prompt to a single sentence to keep the output focused.

**Step 2 – Generation**  
I run the prompt through Stable Diffusion on my local GPU. I set the sampling steps to 30 and the CFG scale to 7 to balance creativity with adherence to the prompt. The output is a 1024 × 1024 px PNG.

**Step 3 – Iteration**  
I generate three variations by tweaking one element at a time – changing the color scheme, adjusting the silhouette thickness, or swapping the background shape. Each iteration takes about a minute on my setup.

**Step 4 – Refinement**  
I import the chosen PNG into Adobe Photoshop. I convert the raster image to a vector shape using the “Image Trace” feature, then clean up stray nodes. I export the final vector at 300 dpi, ensuring the file size stays under 2 MB for easy upload to print‑on‑demand services.

**Step 5 – Testing**  
I place the vector into a mock‑up template in Affinity Designer to see how it looks on a dark‑gray tee and on a white tee. I adjust the contrast if the design disappears on the dark background.

**Limitation**  
The main trade‑off is that AI‑generated artwork often contains intricate details that need manual simplification before it prints cleanly. This extra cleanup step can add 30‑45 minutes to the overall workflow, especially for complex designs.

By following these concrete steps and using the listed tools, I consistently produce tee designs that are ready for production without relying on fleeting trends or time‑bound references.
