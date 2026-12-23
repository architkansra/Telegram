# AI agents tee design

## AI Agents Tee Design

I create tee designs by pairing my visual sense with AI agents that generate vector‑ready artwork. The process is repeatable, scalable, and works whether the article is read tomorrow or months from now.

### 1. Gather visual references  
I open a blank Canva board and collect 8–10 images that capture the style I want: minimalist icons, bold color blocks, or hand‑drawn textures. I tag each image with keywords such as “flat,” “line art,” or “gradient” to keep the search organized.

### 2. Craft the prompt  
I write a concise prompt that tells the AI exactly what to produce. Example:  

```
"Flat vector illustration of a stylized mountain range, three solid colors, high contrast, 1:1 aspect ratio, 512x512 pixels, clean lines, no background"
```  

I use Midjourney, Stable Diffusion, or DALL·E, depending on the tool’s strengths. For Midjourney I set the `--ar 1:1` flag, for Stable Diffusion I choose a 512×512 resolution and a CFG scale of 7 with 30 denoising steps.

### 3. Generate the base image  
I run the prompt 4–5 times, keeping the seed number constant so I can compare variations quickly. I select the version with the cleanest line work and the most accurate color palette. This step typically takes about 30 minutes from start to finish.

### 4. Refine in Photoshop  
I import the chosen PNG into Photoshop. I convert the file to CMYK, adjust the three brand colors to exact Pantone values, and sharpen the edges to 300 dpi. If the AI left a stray pixel or an unwanted texture, I delete it with the clone stamp tool. This manual cleanup usually requires 10–15 minutes per design.

### 5. Export for print‑on‑demand  
I export the final artwork as a transparent PNG at 4500×4500 pixels, which ensures crisp printing on both white and dark shirts. I name the file with a short descriptor, e.g., “mountain‑flat‑v3.png,” to keep the folder organized.

### 6. Upload and price  
I log into Printful, upload the PNG, and set the product type to “unisex tee.” I choose a base cost of $12.00 per shirt and price it at $24.99, which yields a $12.99 profit per sale. I add the design to three size variants (S, M, L) and schedule the listing for immediate availability.

### 7. Honest limitation / trade‑off  
The main trade‑off is that AI agents can sometimes embed copyrighted motifs or trademarked elements in the generated artwork. Even though I review each file manually, I must occasionally redo a design to avoid legal issues, which adds a small amount of extra time to the workflow.

### 8. Why this works timelessly  
The steps rely on tools and file formats that are unlikely to become obsolete soon: vector‑style prompts, standard PNG export, and mainstream POD platforms. Because I focus on clear visual goals and concrete specifications, the same workflow will remain effective regardless of future trends.
