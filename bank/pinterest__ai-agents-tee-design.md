# AI agents tee design

## AI Agents Tee Design

I begin by selecting a niche that translates well to a graphic tee — something simple, bold, and instantly recognizable. For this example I chose a minimalist mountain silhouette because the shape scales cleanly and works in both light and dark fabrics.

First I gather reference images. I pull five high‑resolution photos of mountain ranges from public domain sites and save them in a folder called “mountain_refs”. I then open a vector editor (Adobe Illustrator) and trace one of the images to create a clean black‑outline vector that will become the base of the design.

Next I move to the AI agent. I use Stable Diffusion 2.1 via the Automatic1111 web UI on my local machine. I set the resolution to 1024×1024, enable the “Euler a” sampler, and enter the prompt:

"minimalist black silhouette of a mountain range, flat design, high contrast, no background"

I run the generation three times, each time tweaking the prompt with a single adjective — “sharp”, “soft”, “stylized” — to explore variations. After each output I note the seed number (e.g., 123456789) so I can reproduce the exact result later.

I select the best output, which shows a clean, balanced silhouette with a slight upward curve that fills the central 60 % of the canvas. I download the PNG at 300 dpi.

Now I import the PNG into Illustrator. I use the “Image Trace” function with the “Black and White Logo” preset, then expand the trace to convert it to editable paths. I adjust the anchor points to tighten the curves, ensuring the silhouette stays within a 4‑inch width — the standard printable area for most tee manufacturers. I also add a 0.5‑inch bleed around the edges.

Exporting the final artwork, I choose PNG with a transparent background and 300 dpi resolution. The file size lands at 2.3 MB, which is well within the upload limits of Printful and Teespring.

I upload the PNG to Printful’s dashboard, select a unisex cotton tee (weight 180 gsm), and set the print area to center‑chest. I enable the “auto‑size” option, which automatically scales the design to fit the chosen garment. The preview shows the silhouette positioned 1.5 inches from the shoulder seam, leaving ample margin for stitching.

To test the workflow, I order a single sample. The printed tee arrives with crisp edges, no pixelation, and the black ink holds true on both white and heather‑gray fabrics. The cost per shirt is $12.50, and I set the retail price at $29.99, yielding a gross margin of roughly 58 %.

**Limitation** – The AI‑generated silhouette can appear generic if the prompt is too vague, and the model sometimes adds subtle artifacts along the edges that require manual cleanup in Illustrator. This trade‑off between speed and uniqueness means I must spend additional time refining the vector before the final print, adding roughly 30 minutes to the overall process.

Overall, using an AI agent to create the base artwork cuts the concept‑to‑final step from days to under an hour, while still allowing for precise manual adjustments. The workflow is repeatable, scalable, and works equally well for seasonal collections or niche markets without needing to hire a freelance illustrator each time.
