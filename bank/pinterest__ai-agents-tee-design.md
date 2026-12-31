# AI agents tee design

# AI Agent‑Designed Tee: A Practical Workflow  

I begin every tee design by writing a concise concept brief that specifies the target audience, the core message, and the visual style I want to achieve. For a Pinterest‑focused pin, I keep the brief under 150 words and include exact dimensions: 1080 × 1080 px at 72 PPI for the web version and 300 DPI for a potential print‑on‑demand file.  

**Step 1 – Prompt engineering**  
I use a text‑to‑image model such as Stable Diffusion XL. My prompt follows a strict format:  

```
/imagine prompt: a minimalist line‑art illustration of a rising sun over a mountain ridge, flat colors, limited palette #1A1A1A, #FF6F61, #F5F5F5, high contrast, clean edges, vector‑ready, 4k resolution
```  

I embed the desired color hex codes and the “vector‑ready” keyword to encourage crisp line work. I run the generation three times, selecting the output that best matches the brief.  

**Step 2 – Upscaling and refinement**  
The raw 1024 × 1024 output is upscaled with Topaz Gigapixel AI to 2048 × 2048 px, preserving sharp edges. I then open the file in Adobe Photoshop and apply a subtle “High Pass” filter at a radius of 1.5 px to enhance line definition without introducing noise.  

**Step 3 – Color correction**  
I adjust the hue/saturation curve so that the primary color #FF6F61 stays within a 5 % tolerance across devices. I also add a 20 % transparent margin around the artwork to avoid clipping when the design is placed on a tee mock‑up template.  

**Step 4 – Vector conversion**  
Using Adobe Illustrator’s “Image Trace” feature, I convert the raster image to vectors with the “High Fidelity Photo” preset, then manually clean up any stray points. I set the artboard to 10 × 10 inches at 300 DPI, ensuring the final file meets print‑on‑demand specifications.  

**Step 5 – Export for Pinterest**  
I export a PNG with a transparent background at 1080 × 1080 px, 72 PPI, and a file size under 2 MB to meet Pinterest’s upload limits. I also create a JPG version at 80 % quality for faster loading on the platform.  

**One honest limitation**  
The AI often introduces subtle color shifts in the gradient areas, requiring manual tweaking in Photoshop. This extra step adds roughly 15 minutes per design, trading off pure automation speed for final visual accuracy.  

Overall, this workflow delivers a repeatable, concrete process that balances AI generation with human fine‑tuning, producing tee designs that are ready for both digital pins and printed apparel.
