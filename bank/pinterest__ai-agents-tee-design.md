# AI agents tee design

# AI Agents Tee Design

I design AI‑generated tee graphics for an automated online‑earning platform. Below is the workflow I follow, the tools I use, and the trade‑off I accept.

## 1. Define the core concept  
I start with a short phrase that captures the visual hook.  
- Example: “retro mountain sunrise”  
- I keep it to 2‑4 words to give the model clear direction.

## 2. Choose the generation model  
I use **Stable Diffusion 2.1** via the **Automatic1111** web UI.  
- Model size: 1.5 GB  
- GPU: RTX 3080 (10 GB VRAM)  
- I run the model with **20 inference steps** and **CFG scale 7** for balanced creativity and fidelity.

## 3. Create a prompt template  
I prepend a fixed style tag to every prompt:  
```
<lora:retro_mountain:0.8> <lora:sunrise:0.6> retro mountain sunrise, minimalist line art, flat colors, 1000 px width, 1000 px height, high contrast
```  
- The `<lora>` tags reference custom LoRA weights I trained on my own reference library (≈200 images).  
- The numeric tags (0.8, 0.6) control the influence of each style.

## 4. Generate the base image  
I click “Generate” and wait for the 20‑step output.  
- Typical render time: 12 seconds on my GPU.  
- I save the PNG at 300 dpi for print‑ready quality.

## 5. Refine with post‑processing  
I open the PNG in **Adobe Photoshop**.  
- I apply a **layer mask** to isolate the central graphic.  
- I adjust **Hue/Saturation** to match my brand palette (primary teal, secondary orange).  
- I add a **border** of 5 px in white to ensure the design stands out on dark shirts.

## 6. Export for print‑on‑demand  
I export two versions:  
- **PNG** (transparent background) at 300 dpi for direct upload to POD services.  
- **SVG** (vectorized) using **Inkscape** for scalability on larger apparel items.

## 7. Upload and test  
I upload the PNG to the platform’s API endpoint:  
- I send a POST request with the file and a size parameter (S, M, L).  
- The system returns mock‑up images; I verify that the central graphic remains clear at 5 cm, 10 cm, and 15 cm scales.

## 8. Publish and monitor performance  
I schedule the listing for the next available slot in the catalog.  
- I track click‑through and conversion rates in the dashboard.  
- If the conversion stays below 2 % after two weeks, I iterate on the prompt.

## Honest limitation / trade‑off  
The biggest trade‑off is **creative control vs. turnaround speed**.  
- The AI can produce a high‑quality base image in seconds, but the stylistic nuances I want often require multiple prompt tweaks and manual Photoshop edits.  
- This means each design can take 30‑45 minutes from concept to final PNG, which slows the overall output rate compared to a purely manual illustration process.

By following these concrete steps and using the specified tools, I consistently deliver tee designs that are ready for automated sales, while accepting the necessary time investment for refinement.
