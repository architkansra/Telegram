# AI agents tee design

## AI Agents Tee Design: A Practical Guide

I design tees for an automated online‑earning system, and I rely on AI agents to turn a concept into a printable graphic. Below is the workflow I follow, with the tools, numbers, and steps that keep the process reliable.

### 1. Define the core idea  
I start with a short phrase that captures the visual focus. For example, “minimalist mountain sunrise in pastel tones.” The phrase stays under ten words so the agent can parse it quickly.

### 2. Choose the generation tool  
I use **Stable Diffusion XL** running on a local GPU (RTX 4090) for full control, but I also test ideas in **Midjourney** when I need a quick mood check. Both accept a prompt and return a 1024 × 1024 pixel image.

### 3. Write a detailed prompt  
I add the following elements to the base phrase:

- **Style** – “flat vector illustration” or “hand‑drawn sketch”  
- **Color palette** – “muted teal and coral”  
- **Composition** – “centered, with ample negative space”  
- **Resolution hint** – “high‑detail, 3000 × 3000 pixels”

The full prompt looks like:  

```
minimalist mountain sunrise in pastel tones, flat vector illustration, muted teal and coral, centered, ample negative space, high‑detail, 3000 × 3000 pixels
```

### 4. Generate and select  
I run five variations, each with a different seed number. I keep the one that best matches the negative space requirement; the others are discarded. This step typically yields a usable base image within ten minutes.

### 5. Refine in Photoshop  
I open the chosen PNG in **Adobe Photoshop**:

- Crop to a 12 × 12 inch artboard at 300 DPI (3600 × 3600 pixels).  
- Add a 0.125 inch bleed on all sides.  
- Convert the background to transparent.  
- Apply a subtle grain filter (5 % opacity) to give the design a tactile feel.

### 6. Export for print‑on‑demand  
I export a PNG with a transparent background and a separate PDF with CMYK colors for screen‑printing partners. The file size stays under 5 MB, which meets the upload limits of most POD platforms such as **Printful** and **Gooten**.

### 7. Upload and test  
I upload the PNG to the POD service, select a unisex tee, and generate a mock‑up. I check the print preview at 100 % zoom to verify that fine lines remain crisp. If the preview shows blurry edges, I increase the canvas size by 10 % and re‑export.

### Honest limitation  
The trade‑off I accept is **control versus speed**. When I push the prompt to be ultra‑specific, the AI sometimes adds unexpected details that require manual cleanup, slowing the workflow. Conversely, a very vague prompt produces many irrelevant variations, wasting time on selection.

### Final note  
By sticking to the steps above — clear concept, precise prompt, limited variation set, disciplined Photoshop editing, and exact export settings — I can produce a market‑ready tee design in under an hour, regardless of when the content is read. The process works equally well now and months from now, because it relies on timeless tools and repeatable numbers.
