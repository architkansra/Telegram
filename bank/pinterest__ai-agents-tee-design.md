# AI agents tee design

## AI Agents Tee Design

I create tee designs by pairing a generative AI agent with a few manual steps. First, I select a theme that translates well to a garment silhouette, such as a minimalist mountain range or a stylized typographic quote. Then I gather five reference images that capture the core visual elements; each image is resized to 500 px width to keep the prompt concise.

Next, I open Stable Diffusion XL and enter a prompt that combines the theme with style cues. For example: “minimalist mountain silhouette, flat vector style, limited to three colors, high contrast, suitable for screen printing on a cotton tee”. I set the sampler to Euler a, steps to 30, and CFG scale to 7. The output is a 1200 × 1200 px PNG with a transparent background, which I verify at 300 dpi in Photoshop.

After the initial generation, I iterate four times, adjusting the prompt each round. I might add “sunset gradient” or “negative space” to explore variations. Each iteration yields a new PNG that I save with a sequential filename (design_01.png, design_02.png, etc.). Once I have four options, I import them into Photoshop, align the layers to a 12‑inch canvas, and add a 0.5‑inch bleed margin.

The final step is uploading the selected PNG to a print‑on‑demand platform such as Printful. I choose a unisex tee, set the print area to 10 × 12 inches, and confirm the color profile matches the sRGB setting used by the AI. The platform prints a single sample, and I inspect the color fidelity; the AI’s flat colors translate well, but subtle gradients can appear banded.

**Limitation:** The trade‑off is that AI‑generated artwork may unintentionally incorporate copyrighted motifs, requiring me to review each element manually before publishing. This extra verification step adds about 10 minutes per design, but it protects against legal issues.
