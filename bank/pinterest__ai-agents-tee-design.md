# AI agents tee design

# AI Agent Tee Design

I begin the design process by defining the core concept. I ask myself what message the tee should convey and which visual elements will support that message. For a typical AI‑focused tee, I choose a clean, minimalist illustration that can be reproduced at various sizes without losing clarity.

**Canvas and resolution**  
I set up a 1080 × 1080 pixel canvas at 300 dpi in Adobe Photoshop. This resolution provides enough detail for both large prints and small tag reproductions. I keep the file size under 5 MB to ensure quick loading when sharing on design platforms.

**Prompt engineering**  
I use a text‑to‑image model such as Stable Diffusion XL. I craft prompts that include specific attributes: “minimalist line art of a neural network node, flat colors, limited to three hues, vector‑style”. I run the model with a guidance scale of 7.5 and a sampler of Euler a, generating 4 variations per prompt. I select the version with the strongest silhouette and clear negative space.

**Iterative refinement**  
After the initial output, I import the image into Illustrator. I trace the vector paths using the Image Trace function, set the threshold to 0.45, and expand the result. I then simplify the paths, reducing node count by 30 % while preserving the intended shape. I adjust the color palette to match Pantone 186 C, 2945 C, and 7488 C, ensuring print‑ready CMYK values.

**Layer organization**  
I structure the Photoshop file into three layers: background, main illustration, and optional accent. I keep each layer separate to allow easy color swapping for different product colors. I export the final artwork as a PNG with transparency and as a PDF with spot colors for screen‑printing vendors.

**Testing on mockups**  
I load the PNG into a mockup generator such as Placeit, applying it to a standard unisex tee template. I verify that the design remains legible at a 2 inch chest print size and that the color contrast meets WCAG AA standards for readability. I note any distortion and return to the source file for minor tweaks.

**One honest limitation**  
The trade‑off I accept is detail versus scalability. Highly intricate line work looks striking at full size but can become muddy when reduced to a small tag. To mitigate this, I deliberately simplify complex patterns and rely on bold shapes that retain recognizability at any scale. This approach limits artistic depth but guarantees the design works across all typical tee printing formats.
