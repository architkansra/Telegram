# AI agents tee design

## AI Agents Tee Design

I design AI agents tee shirts by combining prompt engineering, image refinement, and print‑on‑demand workflows. The process is repeatable and can be executed at any time without relying on current trends.

**1. Prompt creation**  
I start with a concise prompt that defines the visual style, color palette, and composition. For example:  
`"minimalist mountain range, pastel gradient, vector art, 8k resolution, clean lines"`  
I specify an aspect ratio of 1:1 for square tee prints and set the stylize parameter to 250 in Midjourney V5. Running four variations gives me a selection range without needing to adjust the prompt repeatedly.

**2. Image generation**  
The AI produces 4‑image batches in under two minutes on a mid‑range GPU. I choose the image with the strongest silhouette and balanced negative space, which is crucial for small‑scale printing.

**3. Manual refinement**  
I open the selected PNG in Photoshop. Using the Pen Tool, I trace the outer edge to create a precise selection, then apply a layer mask to remove any residual background pixels. I zoom to 200 % to verify edge quality, especially around fine details like tree branches. The refined file is saved as a transparent PNG at 300 dpi.

**4. Mockup generation**  
I import the transparent PNG into Placeit’s mockup studio. I select a unisex tee template, set the size to “Large” (which aligns with a standard chest measurement of 38 cm), and apply three view angles: front, side, and flat lay. Each mockup is exported as a high‑resolution JPEG.

**5. Listing preparation**  
The mockups and the clean PNG are uploaded to Printful. I choose a 100% cotton, unisex tee, set the base cost at $12.00, and price the final product at $24.95. The product description highlights “AI‑generated minimalist design, vector‑style artwork, perfect for casual wear.” I add the three mockup images to the gallery, ensuring the transparent PNG is displayed as the primary image.

**6. Workflow automation**  
To speed up repetitive jobs, I use a Python script that calls the Midjourney API, extracts the highest‑resolution image, and triggers the Photoshop action file that performs the masking and export steps. The script runs on a schedule, allowing me to produce new designs without manual intervention.

**Limitation**  
The AI sometimes introduces subtle copyrighted motifs — such as recognizable logos or trademarked patterns — that require manual correction. This trade‑off means I must allocate additional time for legal review, especially when the design includes complex background elements.

Overall, the combination of precise prompt engineering, targeted manual cleanup, and automated publishing creates a reliable pipeline for AI‑generated tee designs that remains effective regardless of when the content is accessed.
