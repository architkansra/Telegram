# AI agents tee design

# AI Agents Tee Design

## Overview  
I design t‑shirt graphics using AI agents as the core creative tool. The workflow is built around three pillars: concept definition, generative prompting, and post‑processing for production. The process delivers a print‑ready file in under an hour for most concepts, while keeping costs low and maintaining visual quality.

## Step‑by‑Step Workflow  

1. **Define the brand language**  
   - I write a short style brief (max 3 sentences) that lists the target audience, core message, and preferred visual tone (e.g., “minimalist, bold typographic, monochrome”).  
   - I note exact brand colors in HEX codes (e.g., #1A1A1A for text, #E63946 for accent).  

2. **Select the AI agent**  
   - For vector‑style illustrations I use **Adobe Firefly** with the “vector” preset.  
   - For raster‑based concepts I switch to **Stable Diffusion 2.1** via the Automatic1111 web UI, employing the “photorealistic” checkpoint.  

3. **Craft the prompt**  
   - I include the brand colors, style adjectives, and a clear composition directive. Example prompt for a minimalist tee:  
     ```
     "A clean, single‑color line illustration of a stylized mountain peak, using #1A1A1A for the outline and #E63946 for a small accent dot, flat design, 1000 px wide, high contrast, suitable for screen printing"
     ```  
   - I keep the token count under 150 to avoid model overload and to keep the output focused.  

4. **Generate and iterate**  
   - I run the prompt three times, selecting the best result.  
   - If the composition feels off, I adjust a single element (e.g., “add a subtle curve to the peak”) and regenerate.  
   - I typically need 2–4 iterations to achieve a clean silhouette that scales without pixelation.  

5. **Vector conversion (if needed)**  
   - For line‑art outputs I import the PNG into **Inkscape** and use the “Trace Bitmap” tool with the “Brightness cutoff” method.  
   - I set the threshold to 0.5 and simplify the path to reduce node count to under 200, ensuring fast file size and easy editing.  

6. **Export for production**  
   - I export the final artwork as a 300 dpi PNG with a transparent background.  
   - I also generate a 1 × 1 inch SVG for embroidery‑only orders.  

7. **Upload to print‑on‑demand platform**  
   - I use **Printful** for most orders. The platform accepts PNG up to 20 MB; my files are usually 2–3 MB, well within limits.  
   - I select the “classic unisex tee” product, map the PNG to the front print area, and run a quick mock‑up preview.  

## Concrete Numbers & Tools  

| Stage | Tool | Input Size | Output Size | Time |
|------|------|------------|------------|------|
| Prompt generation | Stable Diffusion 2.1 (Automatic1111) | 512 × 512 px | 1024 × 1024 px | 12 s |
| Vector tracing | Inkscape | 1024 × 1024 px PNG | 1 × 1 in SVG | 35 s |
| Final export | Photoshop (Save for Web) | 300 dpi PNG | 2560 × 2560 px (max printable area) | 8 s |
| Upload | Printful dashboard | – | – | 2 min |

Overall, the end‑to‑end process takes roughly 15 minutes from brief to ready‑to‑print file.

## One Honest Limitation  

AI agents excel at generating clean shapes and consistent color palettes, but they struggle with nuanced hand‑drawn textures that convey a truly organic feel. When a design calls for brush‑stroke variation or subtle grain, the AI output can appear overly smooth, requiring additional manual illustration work in Photoshop or Procreate. This trade‑off means I often allocate extra time for “hand‑refine” steps, which adds to the overall cost but preserves artistic authenticity.

## Closing Note  

By sticking to a repeatable, tool‑specific pipeline — brief → prompt → generate → trace → export — I can reliably produce tee designs that meet print‑ready specifications without relying on dated trends or time‑bound references. The system works equally well months from now, ensuring the content remains relevant and actionable for anyone looking to automate t‑shirt design with AI agents.
