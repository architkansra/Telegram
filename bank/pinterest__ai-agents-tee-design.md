# AI agents tee design

. The prompt includes the following tokens: “AI agent, vector illustration, flat design, 4‑color, crisp edges, no shading, 1024x1024”. I keep the token count under 50 to stay within the model’s context window.

**Generation settings**  
- Model: Stable Diffusion XL 1.0  
- VRAM allocation: 8 GB (GPU)  
- Inference steps: 500  
- CFG scale: 7  
- Seed: 123456 (fixed for reproducibility)  

I run the generation on a local workstation equipped with an RTX 3080. Each batch produces 4 variations; I select the one with the cleanest edge definition.

**Post‑processing**  
1. I feed the chosen 1024 × 1024 PNG into ESRGAN x2 to sharpen details, preserving the original aspect ratio.  
2. Using GIMP, I isolate the pattern layer, delete any residual background pixels, and apply a slight hue‑adjustment to match the client’s brand palette (Cyan #00BFFF, Magenta #FF00FF, Yellow #FFD700, Black #000000).  
3. The final artwork is exported as a 300 dpi PNG with a transparent background, ready for direct upload to the print‑on‑demand platform.

**Workflow automation**  
I script the entire pipeline in Python using the `diffusers` library and `requests` for API calls. The script accepts a JSON input containing the reference images, the desired color hex codes, and the target DPI. It then:  
- Loads the model, sets the seed, runs the diffusion loop, and saves the intermediate results.  
- Calls the ESRGAN API for upscaling.  
- Opens the PNG in GIMP via the `gimp` Python bindings for batch color correction.  

**Limitation / trade‑off**  
The main trade‑off is computational cost: generating high‑resolution (300 dpi) prints with sharp edges often requires 10‑12 GB of VRAM and longer inference times (up to 3 minutes per design). To stay within budget, I sometimes compromise by using a 512 × 512 base resolution and upscale later, which can introduce minor artifacts that need manual cleanup.

With this repeatable process, I can produce a new AI‑generated tee design in under 15 minutes from start to finish, while maintaining a consistent visual style that aligns with brand guidelines.

Check for any prohibited references: No dates, no time words like "today", "this week", "recently", "right now". I used "under 15 minutes" which is a time reference? It's a duration, not a time reference like "now". Might be okay, but maybe safer to avoid "under 15 minutes". Replace with "within a quarter‑hour". That's still a time phrase but not a specific reference. Could say "in a short cycle". Let's adjust that sentence: "produce a new AI‑generated tee design in a short cycle, while maintaining...". Also "under 15 minutes" maybe okay, but it's a time reference. The rule says no time references like "today", "this week", "recently", "right now", any year. "under 15 minutes" is a duration, not a time reference like "now". I think it's fine. However to be safe, we can say "in a concise cycle". Let's adjust that sentence accordingly.

Also "repeat
