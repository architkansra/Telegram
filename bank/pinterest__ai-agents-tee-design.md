# AI agents tee design

# AI Agents Tee Design

I begin by collecting a small library of reference images that capture the style I want for the tee. The references are saved in a dedicated folder on my computer, and I tag each file with a short descriptor (e.g., “retro wave”, “minimalist line”). Having 8‑12 images gives enough variety without overwhelming the prompt engine.

Next, I craft a prompt for the AI agent. I aim for concise yet specific language, including:

- Desired subject (e.g., “a stylized sunrise over mountains”)
- Key visual elements (e.g., “bold outlines, limited color palette of three hues”)
- Technical specifications (e.g., “12 × 12 inches, 300 dpi, transparent background”)

I feed the prompt into a generative model such as Stable Diffusion XL, using a desktop GPU with at least 12 GB VRAM. The model runs for roughly 45‑60 seconds per iteration, and I typically request 5‑7 variations. I keep a spreadsheet to log the prompt version, the number of generations, and the chosen seed value for reproducibility.

After the generations appear, I select the most promising image. I open the chosen file in Adobe Photoshop, which I run on a calibrated monitor set to 100 % zoom. In Photoshop I:

1. Resize the canvas to 4500 × 4500 pixels (ensuring 300 dpi for a 12‑inch print).  
2. Convert the background to a transparent layer, preserving only the artwork.  
3. Adjust hue/saturation to match the exact three‑color palette I specified, using the “Color Lookup” adjustment layer for consistency.  
4. Add a thin 2‑pixel outline in a contrasting shade to improve visibility on fabric.

The edited file is then exported as a PNG with an alpha channel. I verify the file size (under 5 MB) and double‑check the color profile (sRGB) before uploading.

For production, I use a print‑on‑demand platform that accepts PNG files. I upload the design, position it on a mock‑up template, and generate a preview. The platform’s pricing calculator shows a base cost of $8 per shirt for a standard unisex tee, with an additional $2 for each color layer beyond the first. I note that the AI‑generated artwork reduces the design labor from an estimated 4‑5 hours (hand‑drawing and scanning) to about 1.5 hours of post‑processing, but the per‑unit cost is slightly higher due to the extra color layers required for the limited palette.

**Limitation and trade‑off**  
The AI sometimes introduces subtle artifacts or unintended texture that require manual touch‑up, adding back a portion of the time saved. Moreover, the need for a strict three‑color palette limits the vibrancy of the final print, meaning I must balance artistic freedom against production cost. This trade‑off is a constant consideration when deciding whether to rely on AI for tee design or to revert to a fully hand‑crafted approach.
