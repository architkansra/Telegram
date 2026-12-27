# AI agents tee design

# AI Agent‑Powered T‑Shirt Design: A Step‑by‑Step Workflow  

I begin by writing a concise brief that lists the core visual idea, the target audience, and the exact color palette (e.g., Pantone 186 C, Pantone Cool Gray 11 C). The brief also specifies the required resolution: a 300 DPI canvas sized at 3000 × 3000 pixels, which translates to a 12 × 12‑inch printable area with ample margin for bleed.

**1. Prompt engineering**  
I craft a prompt that includes style cues, composition details, and technical constraints. Example:  

```
"minimalist line art of a soaring eagle, bold black strokes, flat colors, centered composition, 3000x3000 pixels, 300 DPI, vector‑ready, no background"
```  

I use the **Stable Diffusion XL** model, setting **steps = 30**, **CFG = 7**, and **sampler = Euler a**. The output is generated at the exact 3000 × 3000 pixel size, eliminating the need for up‑scaling.

**2. First‑pass review**  
I examine the 4‑to‑6 generated variations. For each image I note the presence of key elements (e.g., eagle silhouette, line weight) and any unwanted artifacts. I typically select the top two candidates for further refinement.

**3. Post‑processing in Photoshop**  
I open the chosen PNG in **Adobe Photoshop**. I verify that the image is truly 300 DPI (Image → Image Size) and that the transparent background is clean. I adjust contrast and saturation using **Curves** to match the Pantone colors from the brief. The file is saved as a PNG with an embedded **sRGB** ICC profile.

**4. Vector conversion**  
To ensure scalability, I import the PNG into **Adobe Illustrator** and run **Image Trace** with the following settings:  

- **Mode:** Black and White  
- **Threshold:** 128  
- **Paths:** 75 %  
- **Corners:** 50 %  
- **Noise:** 2 px  

The resulting vector is cleaned up by deleting stray points and simplifying paths (Object → Path → Simplify, 10 % tolerance). The final AI‑generated artwork is saved as an **AI** file and exported as **SVG** for the printer.

**5. Print preparation**  
The printer requires a 300 DPI PNG with a transparent background and an sRGB profile. I double‑check the dimensions (12 × 12 in) and the bleed (0.125 in). The file is uploaded to the print‑on‑demand platform, where the system automatically creates the required mockups.

### Honest limitation / trade‑off  
The AI may produce inconsistent typography; the generated lettering often requires manual tweaking in Illustrator to achieve crisp, printable text. This extra step adds time but preserves the overall design quality.  

By following these concrete steps — precise canvas size, defined DPI, specific model parameters, and targeted post‑processing — I consistently deliver t‑shirt designs that meet both artistic vision and production requirements, regardless of when the content is accessed.
