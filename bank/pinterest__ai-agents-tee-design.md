# AI agents tee design

# AI Agent Tee Design: A Practical Guide

I begin by selecting a generative model that supports vector‑style output, such as Stable Diffusion XL with the “line‑art” LoRA. The model runs on a workstation equipped with an RTX 4090 GPU, 32 GB of RAM, and a 1 TB NVMe SSD for fast storage.

**Step 1 – Define the visual language**  
I create a short brief that specifies:  
- Tee color: pure white (#FFFFFF)  
- Agent style: minimalist silhouette with subtle circuit‑board pattern  
- Placement: centered, 45 % of the canvas height  
- Resolution: 1024 × 1024 px at 300 DPI for print‑ready quality  

**Step 2 – Craft the prompt**  
I write a prompt that balances specificity and creativity:  
“AI agent wearing a crisp white tee, minimalist line‑art style, subtle blue circuit pattern across the chest, clean vector edges, high contrast, no background”  

**Step 3 – Run the generation**  
I set the inference parameters:  
- Steps: 30  
- Guidance scale: 7.5  
- Number of samples: 8  
- Seed: 123456 (kept for reproducibility)  

The generation takes approximately 12 seconds per sample on the GPU. I select the sample with the cleanest line work and the most balanced pattern density.

**Step 4 – Post‑process**  
I import the chosen PNG into Adobe Illustrator. Using the “Image Trace” function, I convert the raster image to vector paths, then adjust the stroke weight to 0.5 pt for a crisp print. I export the final file as an SVG with a 0.125 in bleed.

**Step 5 – Validate for print**  
I load the SVG into a mock‑up generator that simulates a 100 % cotton tee. The preview shows the pattern remains legible at a 2 in × 2 in print area. I verify that the color profile is set to CMYK (0, 0, 0, 100) to avoid unexpected shifts.

**Limitation / Trade‑off**  
Higher resolution and finer line detail improve print quality, but each additional step in the generation process increases compute time by roughly 20 %. I accept this slower turnaround in exchange for the ability to produce crisp, scalable artwork without raster artifacts.
