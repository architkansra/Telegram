# AI agents tee design

## AI Agents Tee Design

I begin by defining the target audience and the core visual theme. I write a brief brief that lists the key attributes: gender, age range, style preference, and color palette. This brief guides every subsequent prompt.

I select a prompt‑generation framework that runs on Python and calls the OpenAI API. I set the temperature to 0.7 to balance creativity with consistency. I allocate 200‑300 seconds per prompt run, which gives enough time for the model to render details without excessive waiting.

The first prompt I craft is concise yet specific: “A minimalist line‑art illustration of a rising sun over a calm sea, flat design, limited to three colors, suitable for a unisex T‑shirt, high contrast, clean edges.” I feed this prompt to the API and receive a 1024 × 1024 pixel image. I then use the Automatic1111 Stable Diffusion XL interface to upscale the image to 3000 × 3000 pixels, applying a 2× Gigapixel AI upscaler to retain edge sharpness.

I iterate the process five to seven times, each time tweaking one element: I replace “rising sun” with “abstract wave”, adjust the color count from three to four, or change the style tag from “flat design” to “line art”. Each variation yields a new file named sequentially (e.g., design_01.png, design_02.png). I keep a spreadsheet that logs the prompt text, the tool version, the resolution, and the final file size.

Once I have a set of candidate images, I import the chosen file into Inkscape. I convert the raster image to a vector path using the “Trace Bitmap” function, setting the threshold to 0.45 to capture fine details while preserving simplicity. I manually clean the vector nodes, reducing the node count to under 200 for a lightweight file. The vector file is exported as SVG, then rasterized at 300 DPI in Adobe Photoshop for the final print‑ready PNG.

I test the design on a 12‑inch sample shirt using a local screen‑printing service. The printed colors match the on‑screen palette within a 2 % delta‑E, and the line weight remains crisp after washing. I note that the sample cost is $8 per shirt, which I factor into my pricing model.

**Limitation and trade‑off**  
The primary trade‑off is originality versus speed. While AI agents can generate dozens of concepts in minutes, the resulting artwork often lacks the subtle hand‑drawn nuances that a human illustrator can embed through years of practice. I must invest additional time in manual cleanup and color tuning to achieve a brand‑ready look, which reduces the overall speed advantage.
