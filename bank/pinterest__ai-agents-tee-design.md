# AI agents tee design

# Designing T‑Shirt Graphics with AI Agents  

I work as a freelance t‑shirt designer, and I rely on AI agents to speed up the creative phase while keeping the output print‑ready. Below is the exact workflow I follow, the tools I use, the numbers that keep my process consistent, and the one trade‑off I accept.

---

## 1. Define the Concept  

- I start with a clear brief from the client or my own idea list.  
- I write a one‑sentence description, for example “a minimalist mountain silhouette with a bold, handwritten quote.”  
- I note the intended audience (age, style preference) and the color palette (max three colors) to keep the design focused.

## 2. Craft the Prompt  

- I use a structured prompt format that the AI understands: **[subject] + [style] + [composition] + [color] + [output specs]**.  
- Example prompt I feed into the agent:  

  ```
  minimalist mountain silhouette, bold handwritten quote, flat vector style, limited to three colors, 2000x2000 pixel canvas, 300 DPI, transparent background
  ```

- I generate **five** variations per prompt to explore different visual directions without changing the brief.

## 3. Run the AI Agent  

- I run the prompt through **Stable Diffusion XL** on a local workstation equipped with an RTX 4090.  
- The agent returns images at **2048×2048** resolution; I downscale them to **2000×2000** using the built‑in upscaler to keep the pixel count exact.  
- Each generation takes roughly **45 seconds** on my hardware, so a batch of five images consumes about **4 minutes**.

## 4. Select and Refine  

- I pick the strongest composition from the five options.  
- I open the chosen image in **Adobe Photoshop** and perform these edits:  
  1. Adjust contrast and color balance (typically a 10‑15% increase in saturation).  
  2. Remove any background artifacts using the **Select Subject** tool.  
  3. Convert the file to **CMYK** for accurate print colors.  
- The refinement step averages **20 minutes** per design.

## 5. Prepare for Print  

- I export the final file as a **PNG** with a transparent background at **300 DPI**.  
- I also create a **PDF** with bleed (0.125 in) for screen‑printing vendors.  
- File size stays under **5 MB**, which is the limit for most POD platforms.

## 6. Upload and Test  

- I upload the PNG to my print‑on‑demand account (Printful).  
- I run a quick mock‑up on a black tee to verify color contrast; if the white text looks faint, I increase the stroke thickness by **2 px** in Photoshop.  
- The mock‑up process takes about **5 minutes**.

---

### Concrete Numbers That Keep My Workflow Consistent  

| Step | Time per item | Tools | Output Specs |
|------|---------------|-------|--------------|
| Prompt generation | 5 min (including brainstorming) | Notion for notes | Structured text prompt |
| AI image generation | 4 min (5 images) | Stable Diffusion XL (RTX 4090) | 2048×2048 → 2000×2000 |
| Photoshop refinement | 20 min | Photoshop CC | 2000×2000, CMYK, 300 DPI |
| Print‑ready export | 2 min | Photoshop, Printful uploader | PNG 300 DPI, PDF with bleed |

---

## Honest Limitation / Trade‑Off  

The biggest trade‑off is **manual cleanup**. Even though the AI can produce a clean vector‑style image, it often includes subtle artifacts — stray pixels, inconsistent line weight, or color fringes. Removing these imperfections adds roughly **20 minutes** to each design, which can be a bottleneck when I need to deliver multiple shirts in a short window. I accept this because the AI saves me the initial concept‑drawing stage, which would otherwise take **1–2 hours** per sketch.

---

### Why This Process Works Timelessly  

- The steps focus on **concept clarity**, **prompt precision**, and **repeatable production values** rather than fleeting trends.  
- By fixing canvas size, DPI, and color limits, the output remains print‑ready regardless of when the file is accessed.  
- The limitation of manual refinement is a constant; it does not change with market fads, ensuring the workflow stays reliable for any future publication
