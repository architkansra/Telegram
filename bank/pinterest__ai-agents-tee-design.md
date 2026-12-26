# AI agents tee design

## AI Agents Tee Design

I start every tee design by picking a clear concept that can be expressed in a single visual hook. My favorite tool for the initial generation is **Stable Diffusion XL** running on a local GPU, with a CFG scale of 7 and 30 inference steps. I write prompts that include subject, style, color palette, and composition details, for example: “minimalist mountain silhouette, pastel gradient, flat vector style, limited to three colors, high contrast, centered composition”.

After the first render, I generate **eight variations** by tweaking the prompt keywords and adjusting the seed value. Each variation takes roughly **45 seconds** to produce, so the entire batch consumes about **6 minutes** of compute time. I keep the best three results and move them into **Adobe Photoshop**.

In Photoshop I work on a **3000 × 3000 px** canvas with a transparent background. I make precise adjustments: I increase the overall contrast by **15 %**, fine‑tune the hue balance so the palette stays within the three‑color limit, and add a subtle drop shadow to give depth. These edits typically require **30–40 minutes** per design.

Once the visual is finalized, I export the file as a **PNG** with lossless compression and upload it to a print‑on‑demand service such as **Printful**. I set the base price of the tee at **$22**, which covers production costs and leaves a margin of about **$8** per sale.

**Limitation and trade‑off:** the main trade‑off is the need for meticulous prompt engineering and manual clean‑up. AI models can inadvertently embed copyrighted elements or produce off‑grid details that require additional **30 minutes** of hand‑editing to ensure the design is fully original and print‑ready. This extra step adds to the overall workload but is essential for maintaining quality and legal safety.
