# AI agents tee design

# AI Agents Tee Design

I create tee shirt graphics by pairing a generative AI agent with manual refinement. The workflow is repeatable, measurable, and works regardless of when the design is viewed.

## 1. Define the core concept  
I start with a concise brief: a target audience, a central theme, and 2‑3 visual keywords (e.g., “retro mountain silhouette, bold line art, limited palette”). This keeps the prompt focused and reduces iteration cycles.

## 2. Choose the AI engine  
I use Midjourney v5 for its stylistic control and Stable Diffusion XL for custom model training. I allocate a budget of $0.12 per image for Midjourney and $0.04 per image for Stable Diffusion, based on API pricing.

## 3. Craft the prompt  
I embed concrete parameters:  
- **Style tag** – “flat illustration”  
- **Resolution tag** – “1024x1024”  
- **Color limit** – “3‑color palette”  
- **Aspect ratio** – “1:1”  

A sample prompt:  
```
flat illustration of a minimalist mountain silhouette, bold line art, 3‑color palette, 1024x1024, --v 5
```

## 4. Generate and select  
I run 12 variations per concept. I keep the top 3 based on visual clarity and brand alignment. This step typically consumes 15 minutes of compute time.

## 5. Refine in vector software  
I import the chosen PNG into Adobe Illustrator. I convert the raster image to vectors using Image Trace, then adjust anchor points to improve edge sharpness. I spend roughly 20 minutes per design on this stage.

## 6. Final export  
I export three file types:  
- **PNG** (300 dpi) for web previews  
- **SVG** for print‑ready scaling  
- **PDF** for client delivery  

## 7. Pricing and turnover  
A typical turnaround for a client is 48 hours from brief to final files. My average cost per design, including AI fees and software subscription, is $2.85.

## Honest limitation  
The trade‑off is that AI‑generated motifs can feel generic; the flat illustration style often produces similar line‑weight patterns across different concepts. To counteract this, I always add a manual tweak — adjusting line thickness or swapping a color — to ensure each tee stands out.

---

By following these concrete steps and using the specified tools, I consistently deliver tee designs that are ready for production, scalable, and cost‑effective, while being aware of the stylistic limitation that requires human refinement.
