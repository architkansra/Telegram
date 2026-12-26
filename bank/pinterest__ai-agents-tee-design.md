# AI agents tee design

# AI Agents for Tee Design

I design tee graphics using AI agents, and I share the exact workflow that works for me.

## Choose the model and set up the canvas  
I use Stable Diffusion 2.1 with a 512 × 512 pixel canvas. I set the output resolution to 300 DPI and export the final PNG at 4000 × 4000 pixels, which prints cleanly on a 12 × 12 inch shirt. The model runs on a local GPU with 8 GB VRAM; if you use a cloud service, select the “high‑quality” preset.

## Write a precise prompt  
I craft prompts that include concrete visual elements and constraints. Example: “minimalist mountain silhouette, flat vector style, limited to three colors – teal, charcoal, and white, centered composition, no text, high contrast”. I keep the prompt under 20 words to avoid ambiguity.

## Generate and iterate  
I run the model with a CFG scale of 7 and 50 inference steps. I generate 8 variations per prompt, then select the top 2 for further refinement. I repeat this process 6 times, each iteration narrowing the focus. This yields a set of 48 candidate designs.

## Refine in Photoshop  
I import the chosen PNG into Photoshop. I adjust the color balance to match the shirt’s base color, apply a 2 px stroke to improve edge definition, and export a CMYK‑ready PDF at 300 DPI. I also add a 0.125 inch bleed margin.

## Test print and finalize  
I send the PDF to a local print shop that uses direct‑to‑garment printing. I request a single sample on 100 % cotton to verify color fidelity and placement. The sample costs about $15 and takes 2 days to arrive.

## Honest limitation  
The main trade‑off is the time required for high‑quality renders versus speed; each full iteration can take 10–15 minutes on my setup, which slows the overall design cycle. Balancing detail with turnaround time is essential.

By following these concrete steps, I consistently produce tee designs that look sharp on fabric and retain the flexibility to adapt the artwork for future collections.
