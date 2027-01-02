# AI agents tee design

# AI Agent‑Powered Tee Design

I begin by selecting a generative AI platform that can produce vector‑ready artwork. My go‑to tool is Midjourney, accessed through Discord, because it accepts detailed textual prompts and outputs images at 1024 × 1024 pixels with lossless PNG files. I also keep Stable Diffusion on a local machine for fine‑tuned control; I configure it to render at 2048 × 2048 pixels and then downscale to 300 dpi for print.

First, I compile a reference folder. I collect 15‑20 existing tee designs from public marketplaces, focusing on simple shapes, bold color blocks, and clear negative space. I note which elements tend to attract the most clicks—typically a central graphic, a limited palette of 2‑3 colors, and a clean silhouette.

Next, I craft a prompt that balances specificity with creative freedom. I write:

"Minimalist line art of a stylized mountain range, single continuous stroke, black on white background, high contrast, suitable for screen printing, vector‑ready, 1024 × 1024 px"

I run the prompt three times, adjusting the “stylize” parameter from 250 to 500 to see how much abstraction the model introduces. Each generation consumes about 30 seconds on my GPU, and I keep the best two results for further editing.

After the initial outputs, I import the PNG files into Affinity Designer. I trace the lines with the Pen tool, converting the raster image to a vector path. I set the stroke width to 2 pt and ensure all shapes are closed paths, which is essential for screen‑printing workflows. I then assign a limited color palette: a deep navy (#0A1F44), a bright teal (#00C5B7), and a crisp white (#FFFFFF). The total file size stays under 2 MB, which keeps the upload process smooth on POD platforms.

To test printability, I export a 300 dpi PDF with a 0.125 in bleed on all sides. I run the file through a free online preflight checker, which flags any stray pixels or non‑vector elements. The checker reports zero issues, confirming that the design meets the technical requirements of most print‑on‑demand services.

I then move to the product mock‑up stage. Using Placeit, I upload the PDF and select a unisex tee template. I position the design centered, scaling it to occupy 60 % of the chest area. The mock‑up generator renders the image in real time, allowing me to verify that the colors appear as expected on fabric. I make a minor tweak: I increase the teal contrast by 15 % in the LAB color space to ensure it stands out on dark‑colored shirts.

The final step is uploading the design to a POD marketplace. I fill in the title field with “Minimalist Mountain Line Art Tee,” set the price to $24.99, and choose a royalty rate of 15 %. I add a short description that highlights the single‑stroke technique and the limited color scheme, which helps the listing stand out in search results.

**Limitation and trade‑off**  
The AI often introduces subtle artifacts—tiny speckles or uneven line weight—that require manual cleanup in the vector stage. Spending additional time refining the paths reduces the overall speed of the workflow, creating a trade‑off between turnaround time and final polish. I mitigate this by limiting the number of AI generations per concept to three, which keeps the editing load manageable while still providing enough variation to choose from.

By
