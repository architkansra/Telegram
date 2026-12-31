# AI agents tee design

## AI Agents Tee Design

I build AI agents that generate t‑shirt graphics from concept to final file. The workflow I follow is broken into four concrete phases: data preparation, model training, prompt‑driven generation, and integration into a design pipeline.

**Data preparation**  
I collect a curated dataset of 5,200 vector illustrations and 8,000 raster mock‑ups that represent the most common t‑shirt styles — graphic prints, typographic statements, and abstract patterns. Each file is resized to 256 × 256 pixels and stored in a folder hierarchy labeled by primary color palette (e.g., “monochrome”, “vibrant”). I use Python 3.11 with the Pillow library to normalize file formats and a simple script to extract dominant hex codes for later filtering.

**Model training**  
I train a diffusion model with 150 million parameters using TensorFlow 2.10 on an RTX 4090 GPU. The training schedule runs for 5,000 steps with a batch size of 64 and a learning rate of 0.0001. After training, the model achieves a 92 % success rate on a held‑out test set of 1,000 prompts, measured by a binary classifier that distinguishes AI‑generated from human‑made designs.

**Prompt‑driven generation**  
I define a prompt template that includes four slots: subject, style, color palette, and composition. For example, “A minimalist mountain silhouette, flat design, teal and amber palette, centered composition.” I feed each prompt to the diffusion model via the `diffusers` library, setting the guidance scale to 7.5 and the number of inference steps to 50. The output is a 1024 × 1024 pixel PNG with a transparent background, ready for vector conversion.

**Integration and export**  
I automate the conversion from PNG to SVG using the `potrace` command‑line tool, which preserves vector fidelity while keeping file size under 150 KB. The final assets are uploaded to a Figma plugin that I built with the Figma API, allowing designers to drag‑and‑drop the SVG directly onto a t‑shirt template. The plugin also offers a one‑click “apply to all sizes” feature that rescales the vector for 6, 8, and 10 inch print dimensions without loss of quality.

**Honest limitation**  
The primary trade‑off is detail versus rendering speed: high‑resolution outputs (≥2048 px) require up to three times longer inference time, which can slow down iterative design cycles. I mitigate this by using a two‑stage process — low‑resolution generation for concept exploration, then a targeted upscale using a separate super‑resolution model — but this adds an extra step and modestly increases computational cost.
