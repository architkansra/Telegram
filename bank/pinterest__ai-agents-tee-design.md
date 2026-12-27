# AI agents tee design

# AI Agent‑Powered Tee Design  

I begin every tee design project by narrowing the concept to a handful of clear parameters. First, I pick a niche — such as “minimalist nature,” “retro gaming,” or “abstract geometry” — and list three to five visual keywords that will guide the AI. This keeps the prompt focused and reduces the number of unwanted variations I have to discard.  

Next, I choose an image‑generation model that balances quality and speed. For my workflow I rely on **Stable Diffusion XL** running on a local GPU. I set the canvas size to **768 × 768 pixels**, use a **CFG scale of 7**, and run **30 diffusion steps**. These settings give me crisp details while keeping generation time under two minutes per image.  

My prompt structure follows a simple template:  

```
[subject] in [style], [color palette], [composition], centered on a white cotton tee, high‑contrast, 4k resolution
```  

For example: “A stylized mountain range in pastel teal and coral, flat vector style, centered on a white cotton tee, high‑contrast, 4k resolution.” I keep the prompt under 60 tokens so the model stays on target.  

After the first generation, I produce **5–7 seed variations** by changing the random seed only. I select the two strongest candidates and run an **upscaling pass** with **Gigapixel AI** to reach **3000 × 3000 pixels** at **300 DPI**. This size meets the print‑ready requirements for most on‑demand services.  

Color fidelity is the next hurdle. I import the upscaled PNG into **Adobe Photoshop**, convert the file to **CMYK**, and verify that the hex values translate to printable inks. I pay special attention to the teal and coral tones, adjusting them with selective color curves until the mock‑up looks consistent across different fabric colors.  

Once the artwork is print‑ready, I create a mock‑up. I use **Placeit’s smart‑object templates** or Photoshop’s **Smart Object** feature to place the design on a **standard unisex tee** (size M). I check that the design occupies **10–12 inches** of printable area, leaving a safe margin of at least **0.5 inches** from the seam.  

The final step is uploading the file to an on‑demand platform such as **Printful** or **Printify**. I select the **100% cotton, 180 gsm** tee, enable the **transparent background** option, and run a quick preview to confirm alignment.  

**Limitation and trade‑off**  
The main trade‑off I encounter is texture fidelity. AI‑generated images can appear overly smooth, which may not translate well to the tactile feel of a fabric surface. To counter this, I often add **hand‑drawn line work or subtle grain** in Photoshop after the AI step, which adds a few extra minutes but preserves the uniqueness of the final product.  

By following these concrete steps — defining a tight concept, using specific model settings, iterating with controlled seeds, upscaling to print resolution, managing color conversion, and validating with a mock‑up — I create tee designs that remain viable regardless of when the content is accessed.
