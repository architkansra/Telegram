# AI agents tee design

# AI Agents Tee Design  

I create tee designs by pairing a generative AI agent with my own visual refinement process. Below is the workflow I follow, the tools I use, and the concrete numbers that keep the process reliable and repeatable.

## 1. Define the brief  

- **Target audience**: casual gamers aged 18‑35 who prefer bold, minimalist graphics.  
- **Design constraints**: single‑color print, maximum file size 30 MB, aspect ratio 1:1 for print‑on‑demand platforms.  
- **Mood board**: I collect 10 reference images from public domain archives and save them in a dedicated folder on my desktop.

## 2. Prompt engineering with the AI agent  

I use **Stable Diffusion 2.1** via the **Automatic1111** web UI on a local machine equipped with an RTX 3080 GPU.  

- **Prompt structure**: `[subject] + [style] + [color] + [composition] + "high contrast, vector‑ready"`.  
- **Example prompt**: “retro joystick, flat illustration, neon cyan, centered, high contrast, vector‑ready”.  

I run the agent 12 times, varying only the subject term (e.g., “pixel heart”, “minimal mountain”, “abstract wave”) while keeping the rest constant. Each run produces a 1024 × 1024 PNG at 300 dpi.

## 3. Selection and upscaling  

From the 12 outputs, I pick the two strongest candidates based on composition balance and line clarity.  

- **Upscaling**: I feed the chosen images into **Topaz Gigapixel AI** set to “Standard 2×”. The resulting files are 2048 × 2048 pixels, still under the 30 MB limit after compression with **TinyPNG** (average size 2.3 MB).

## 4. Manual refinement in Photoshop  

I open the upscaled PNGs in **Adobe Photoshop 2024** (64‑bit).  

- **Layers**: I separate background, foreground, and text elements onto distinct layers.  
- **Color correction**: Using the “Selective Color” adjustment, I fine‑tune the neon cyan to match the exact CMYK values required by the printer (C = 100, M = 0, Y = 0, K = 0).  
- **Vector conversion**: For the foreground shapes, I apply “Image Trace” with “High Fidelity Photo” preset, then clean up the paths manually.  

## 5. Export for print‑on‑demand  

- **File format**: PNG with transparency.  
- **Dimensions**: 3000 × 3000 pixels (ensures 300 dpi at 10 inches, the typical print size).  
- **Naming convention**: `designname_colorcode_version.png` (e.g., `joystick_neon01_v1.png`).  

I upload the final files to a print‑on‑demand service, set the product to “unisex tee – classic fit”, and configure the mockup to display the design centered on the chest area.

## 6. Workflow summary (numbers at a glance)  

| Step | Tool | Input size | Output size | Time (approx.) |
|------|------|------------|-------------|----------------|
| Prompt generation | Stable Diffusion (Automatic1111) | 1024 × 1024 | 1024 × 1024 | 30 s per run |
| Upscaling | Topaz Gigapixel AI (2×) | 1024 × 1024 | 2048 × 2048 | 1 min per image |
| Compression | TinyPNG | 2.5 MB | 2.3 MB | 5 s per file |
| Photoshop refinement | Photoshop 2024 | 2048 × 2048 | 3000 × 3000 | 8‑12 min per design |

## 7. Honest limitation / trade‑off  

The AI agent excels at generating clean line art, but it often produces color gradients that are difficult to translate accurately to the limited CMYK palette of most POD printers. I must spend additional time in Photoshop adjusting hues, which adds to the overall production time and can introduce slight inconsistencies across different color monitors. Balancing the speed of AI generation with the manual color work is the key trade‑off in this workflow.  

---  

This process delivers a repeatable, high‑quality tee design pipeline that can be executed months apart without losing relevance, because it relies on timeless visual principles and concrete technical steps rather than fleeting trends.
