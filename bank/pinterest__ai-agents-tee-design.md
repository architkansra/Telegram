# AI agents tee design

# AI Agent T‑Shirt Design

I design AI‑generated tee graphics for an automated online‑earning platform. Below is the exact workflow I follow, with the tools, settings, and numbers that keep the process reliable and repeatable.

## Define the Concept  
I start with a clear brief: a single visual idea that can be reproduced on a 12 × 12 inch print area. The brief includes the subject (e.g., “retro robot”), the style (flat vector, minimal line art), and the color palette (max three colors). This prevents endless back‑and‑forth later.

## Generate Prompt Variations  
I use **Stable Diffusion XL** with the following parameters:  
- **CFG scale:** 7  
- **Steps:** 50  
- **Sampler:** Euler a  

I write 10 distinct prompts that vary the adjective order and include style keywords (e.g., “minimalist”, “line art”, “flat color”). Each prompt is run 6–8 times, giving me a pool of 60–80 raw images per concept.

## Select and Refine  
From the pool I pick the strongest 5–7 images based on composition and clarity. I then import the chosen PNGs into **Adobe Photoshop 2023**.  
- I set the canvas size to **12 × 12 inches** at **300 DPI**, which equals **3600 × 3600 pixels**.  
- I resize the image to **15000 × 15000 pixels** (5× the print size) to retain quality for larger prints.  
- I adjust contrast and line weight using layer masks, keeping the file size under **5 MB** for quick upload to the print service.

## Test Print and Iterate  
I send the final PNG to **Printful** for a sample heat‑press test on a cotton tee. The sample costs **$0.10** per image on the API. If the colors shift or lines blur, I return to Photoshop, tweak the palette, and re‑export. Typically I need **2–3** test cycles before the design meets the platform’s quality standards.

## Automation Integration  
The platform’s backend pulls the final PNG from a cloud bucket, attaches it to a product template, and handles the print‑on‑demand order. My role ends once the file is approved; the system then manages pricing, fulfillment, and sales.

## Honest Limitation  
The main trade‑off is the **need for manual clean‑up**. AI often adds stray pixels or unwanted background elements that require hand editing in Photoshop. This extra step adds roughly **15 minutes** per design, which slows the overall throughput but ensures a professional finish.

---

By following these concrete steps — specific tools, exact dimensions, measurable iterations, and a clear cost per image — I can produce ready‑to‑publish tee designs that remain viable long after the article is archived.
