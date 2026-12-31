# AI agents tee design

# AI Agents Tee Design

## Overview  
I design tee graphics using AI agents, blending prompt engineering with post‑processing. The result is a printable artwork that can be sold on merch platforms without a traditional illustrator.

## Concept Definition  
I start by writing a concise concept brief that lists the theme, color palette, and target audience. For a “mountain sunrise” design I note:  
- Theme: mountain landscape with sunrise gradient  
- Palette: teal, amber, charcoal  
- Audience: outdoor enthusiasts, ages 18‑35  

I limit the brief to 3‑5 bullet points to keep the prompt focused.

## Tool Selection  
I use three tools in a fixed workflow:  
1. **Midjourney** for initial concept generation – I run the model with a “--v 5” flag and a “--ar 1:1” aspect ratio.  
2. **Stable Diffusion XL** on a local RTX 4090 GPU for fine‑tuning – I set the sampler to “Euler a”, steps to 50, and CFG scale to 7.  
3. **Adobe Photoshop** for final cleanup – I employ the “Select and Mask” feature and the “Clone Stamp” tool.  

Each tool has a specific role; I never skip a step because the combination yields the highest fidelity.

## Prompt Engineering Steps  
1. I draft a base prompt: “A stylized mountain silhouette at sunrise, teal and amber gradient, minimal line art, high contrast”.  
2. I add modifiers for detail: “8k resolution, vector‑style outlines, no text”.  
3. I generate three variations by changing the adjective order (“sunrise over mountain” vs “mountain at sunrise”).  
4. I select the version with the cleanest silhouette and the most balanced color distribution.  

The process typically takes about 30 minutes of prompt tweaking before the first image renders.

## Generation Parameters  
- Canvas size: 3000 × 3000 px (300 DPI for print)  
- File format: PNG with transparent background  
- Iterations: 5 minutes per run on the GPU, 2 runs per variation  

I keep a log of the exact prompt strings and seed numbers; this ensures reproducibility if I need to revisit a design later.

## Post‑Processing Workflow  
1. I import the PNG into Photoshop and verify that the transparent background is intact.  
2. I use “Select and Mask” to remove any residual background pixels, spending roughly 10 minutes per file.  
3. I apply a “Curves” adjustment to boost contrast, then a “Color Balance” tweak to match the palette.  
4. I export a 4000 × 4000 px version for high‑resolution printing and a 1080 × 1080 px version for social media.  

The entire post‑processing stage averages 45 minutes per design.

## File Preparation for Print  
I convert the final PNG to a CMYK PDF using Photoshop’s “Export As” function, setting the bleed to 0.125 in. I embed the color profile “US Web Coated (SWOP) v2” to avoid color shifts. The PDF is uploaded to the print‑on‑demand service, where I select a 100% cotton tee with a 1‑inch printable area.

## One Honest Limitation  
The main trade‑off is the need for manual clean‑up. AI agents can generate stray pixels
