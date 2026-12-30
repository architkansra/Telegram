# AI agents tee design

# AI Agents for T-Shirt Design

I begin every project by sketching a quick concept on paper, then translate that idea into a digital prompt for an AI image generator. My workflow is built around three core tools: **Midjourney**, **Stable Diffusion**, and **Adobe Photoshop**.  

**1. Define the visual brief**  
I write a concise description that includes subject, style, color palette, and composition. A typical brief looks like: “a minimalist line‑art fox wearing a vintage baseball cap, muted teal and orange, centered composition, flat illustration.”  

**2. Choose the generator and set parameters**  
- **Midjourney**: I use the “–ar 1:1” aspect ratio for square tees and the “–v 5” model version.  
- **Stable Diffusion**: I load the “sd‑xl‑base‑1.0” checkpoint, set the sampler to “Euler a”, and adjust the CFG scale to 7.5.  

**3. Generate the base image**  
I run the prompt through the chosen engine and wait for the output. On a RTX 4090 workstation, a 12 × 12 inch canvas at 300 DPI (3600 × 3600 pixels) usually renders in 6–8 minutes. I keep the prompt length between 25 and 35 words to stay within the token limit while preserving detail.  

**4. Refine in Photoshop**  
After the AI delivers the raw file, I open it in Photoshop. I crop to the exact tee dimensions (12 × 12 inches) and increase the resolution to 300 DPI if needed. I then add a transparent background layer, adjust line weight, and apply a subtle color overlay that matches the garment’s fabric tone.  

**5. Export for production**  
Finally, I export the design as a PNG with a transparent background and a separate high‑resolution PDF for the printer. The PNG file size averages 4.2 MB, well within most print‑on‑demand platforms’ limits.  

**Limitation and trade‑off**  
The primary trade‑off is the balance between prompt specificity and generation speed. When I add many fine‑grained descriptors — such as exact line thickness, fabric texture, and lighting direction — the AI takes longer to compute and occasionally introduces unwanted elements that require manual correction in Photoshop. Reducing detail speeds up the process but can result in a less precise final artwork.  

Overall, this repeatable process lets me produce a polished tee design in under an hour from concept to print‑ready file, while staying within the technical constraints of typical print‑on‑demand services.
