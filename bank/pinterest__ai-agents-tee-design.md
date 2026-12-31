# AI agents tee design

## AI Agents Tee Design

I design AI agents tee designs for an automated online‑earning system. My workflow begins with a 2560 × 2560 pixel canvas set at 300 DPI, which matches the standard print size for most apparel suppliers. I choose Stable Diffusion XL as the base model because it balances detail and speed.

First, I craft a concise prompt that stays under 20 words: “minimalist AI agent wearing a sleek circuit‑patterned shirt, flat design, vector style, muted teal and charcoal palette.” The prompt is fed into the model with a seed value of 12345 to ensure reproducibility. I run five inference steps with a CFG scale of 7, which gives enough guidance while keeping the generation fluid.

Once the initial image appears, I upscale it using the built‑in upscaler to 5120 × 5120 pixels. This step preserves edge sharpness for screen‑printed fabrics. I then export the file as a lossless PNG, which retains the full color depth required for DTG (direct‑to‑garment) printing.

To finalize the design, I open the PNG in Adobe Illustrator. I trace the vector paths, adjust the line weight to 0.5 pt for optimal printability, and apply a spot‑color swatch that matches the client’s brand palette. The final file is saved as an AI document with layers intact, ready for the production team.

**Limitation and trade‑off**  
The main trade‑off is that AI‑generated color palettes can drift from the exact brand hex codes I specify, requiring manual correction in Illustrator. While the AI speeds up concept creation, the extra step of color alignment adds time to the overall process.
