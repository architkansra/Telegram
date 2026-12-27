# AI agents tee design

# AI Agents Tee Design

I start by defining the visual theme for the tee, usually a concise phrase that captures the core idea. For example, “minimalist mountain silhouette with a bold sans‑serif tagline.”  

Next, I select an AI image generator that matches the desired style. I typically use **Stable Diffusion 2.1** with a **1024 × 1024** pixel canvas because the resolution balances detail and file size. I set the guidance scale to **7.5** and the inference steps to **30** to achieve crisp edges while keeping the generation time under two minutes per image.  

I then run **five** variations, each with a different seed value, to explore stylistic range. After the outputs appear, I open the best candidate in **Adobe Photoshop CC 2023**. I crop the image to a **3:1** aspect ratio (e.g., 3000 × 1000 px) to fit standard tee printing templates. I increase the contrast by **+15** and apply a subtle **sharpen** filter (radius 0.5 px) to enhance the silhouette’s definition.  

For the tagline, I choose a **Montserrat Bold** font at **120 pt** size, centered horizontally with a 100 px margin from the top edge. I convert the text to a vector shape and align it using the **Smart Guides** feature to ensure perfect centering.  

To prepare the final file for print, I export the composition as a **PNG** with a transparent background at **300 dpi**. The resulting file size is approximately **4.2 MB**, which fits comfortably within most print‑on‑demand platforms’ upload limits.  

**Limitation / trade‑off:**  
The AI often produces generic mountain shapes that lack the unique texture I prefer, requiring manual tweaking in Photoshop. This extra step adds roughly **30 minutes** to the workflow, balancing speed against artistic individuality.
