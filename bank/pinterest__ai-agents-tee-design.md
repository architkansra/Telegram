# AI agents tee design

## AI Agent‑Generated Tee Design for Pinterest Pins

I begin by selecting a core theme that aligns with the brand’s visual language. For each concept I write 8–10 detailed prompts, varying the style adjectives and composition cues. Example prompt: “minimalist line art of a sunrise over a mountain ridge, flat vector style, limited to three colors, high contrast, centered composition.” I run these prompts through a Stable Diffusion XL model on a dedicated GPU, requesting 12 distinct outputs per prompt to ensure diversity.

The canvas size for the final tee artwork is set to 1080 × 1080 pixels, which matches Pinterest’s preferred 1:1 aspect ratio and retains sufficient resolution for both digital pins and print. I export each generated image as a PNG at 300 DPI, which preserves crisp edges when the design is scaled for screen printing.

Next, I import the PNGs into Adobe Photoshop. I use the “Select Subject” tool to isolate the primary graphic, then apply a “Layer Mask” to remove background artifacts. I experiment with five color palettes, adjusting hue, saturation, and brightness using the “Color Balance” and “Selective Color” adjustment layers. For each palette I create a duplicate layer set to “Multiply” to test overlay effects, ensuring the final tee maintains legibility on both light and dark fabrics.

After the visual refinement, I export the final artwork as a high‑resolution PDF with embedded CMYK colors for the print vendor. I also save a compressed PNG version (8 MB) for uploading to the Pinterest design pin system, which automatically generates the pin preview.

**Concrete steps I follow:**
1. Define theme → write 8–10 prompts per concept.  
2. Generate 12 variations per prompt via Stable Diffusion XL.  
3. Choose top 3 outputs based on composition and color harmony.  
4. Refine in Photoshop: isolate subject, apply masks, test 5 palettes.  
5. Export print‑ready PDF (300 DPI, CMYK) and web‑ready PNG (1080 × 1080).  

**Honest limitation:** The AI can produce motifs that feel generic, which means I must invest additional time in manual tweaking to achieve a truly distinctive brand voice. This trade‑off between rapid generation and bespoke refinement is the primary constraint I manage throughout the workflow.
