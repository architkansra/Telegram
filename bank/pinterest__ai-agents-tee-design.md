# AI agents tee design

## AI Agents Tee Design  

I start by selecting a generative model that I can control directly, such as Stable Diffusion XL running in the Automatic1111 web UI. I set the canvas size to 1080 × 1080 pixels at 300 dpi, which matches the standard printable area for most tee‑print providers.  

The prompt I craft is deliberately specific:  

```
minimalist mountain silhouette, bold vintage script “Adventure Awaits”, limited palette teal and coral, flat vector style, high contrast, clean edges
```  

I run the model with a CFG scale of 7 and a batch size of 4. After the first generation, I review the four outputs, keeping the one with the sharpest line work and the most accurate color balance.  

For each iteration I tweak the prompt by adding or removing adjectives, for example:  

- adding “high contrast” to emphasize edge definition,  
- removing “blurred” to avoid soft edges,  
- specifying “transparent background” to simplify later compositing.  

Typically I iterate five to seven times, which consumes about two hours of compute time on a single RTX 3080.  

Once I have the preferred raster image, I open Adobe Photoshop. I upscale the file to 4500 × 4500 pixels using Preserve Details 2.0, then convert the color mode from RGB to CMYK to ensure accurate print colors. I add a 0.125‑inch bleed around the edges and save the final file as a PNG with a transparent background.  

The printed tee size I target is 12 × 12 inches, which requires a 300 dpi file at that dimension. I upload the PNG to a print‑on‑demand service such as Printful, select the “standard crew neck” tee, and confirm the mock‑up matches the design proportions.  

**Limitation** – The AI can sometimes embed subtle copyrighted motifs or trademark‑like elements that are not obvious in the preview. Verifying the design for originality adds an extra manual step and may require re‑prompting or post‑processing, which reduces overall speed.  

Overall, the workflow is repeatable, relies on concrete tools and measurements, and delivers a ready‑to‑print tee design without depending on fleeting trends or temporal references.
