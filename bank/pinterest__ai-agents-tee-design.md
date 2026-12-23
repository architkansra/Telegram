# AI agents tee design

# Designing AI‑Agent T‑Shirt Graphics That Perform on Pinterest  

I’ve been turning AI‑generated concepts into printable tee designs for a few years now, and the workflow that consistently drives clicks on Pinterest looks roughly like this.  

## 1. Define the niche and the visual language  
* **Target audience** – developers, data‑science students, and hobbyist makers who follow “AI art” boards.  
* **Core motifs** – stylized neural‑network nodes, circuit‑board silhouettes, minimalist robot heads, and glitch‑style typography.  
* **Color palette** – 3‑color max per design (e.g., #0A0A0A, #00FFAA, #FF3366) to keep screen‑print costs low and the pin thumbnail readable at 236 px width.  

## 2. Prompt engineering in Midjourney v6 (or Stable Diffusion XL)  
| Step | Prompt fragment | Reason |
|------|----------------|--------|
| Base | `vector illustration, flat design, 3‑color palette, centered composition` | Guarantees clean edges for screen printing. |
| Subject | `AI agent, abstract neural network, subtle glitch effect` | Keeps the concept recognizable but not overly literal. |
| Style | `retro‑futurism, 80s synthwave aesthetic, thick outlines` | Aligns with the visual language that Pinterest users repin. |
| Technical | `--ar 4:5 --v 6 --q 2 --stylize 750` | 4:5 aspect matches the 1080 × 1350 px pin size; quality and stylize settings give a polished look without excess detail. |

I typically generate **12–15 variations** per prompt batch, then cull to the **top 5** that read well at 150 px thumbnail size.  

## 3. Vector cleanup in Adobe Illustrator  
1. **Image Trace** – `High Fidelity Photo` → `Expand`.  
2. **Simplify** – `Object > Path > Simplify` at 98 % curve precision to drop unnecessary anchor points.  
3. **Color separation** – Create three spot‑color swatches (Pantone  Black, 802 C, 1795 C) and assign each shape.  
4. **Artboard** – Set to **1080 × 1350 px**, 300 dpi, with a 0.125 in bleed on all sides.  

This step usually takes **8–12 minutes** per design.  

## 4. Mock‑up and pin creation in Canva (free tier)  
* **Template** – “Pinterest Pin – Portrait” (1080 × 1350).  
* **Place** the vector export (PNG with transparent background) on a plain tee mock‑up (front view, 100 % scale).  
* **Add** a single line of copy: “Neural‑Net Tee – Limited Run”. Font: **Space Mono**, 48 pt, centered, color #FFFFFF with a 2 px stroke in the accent hue.  
* **Export** as **PNG, 300 dpi**, file size < 2 MB.  

## 5. Upload to Print‑on‑Demand (Printful) and schedule pins  
* **Product** – Unisex Staple T‑Shirt, 100 % combed ring‑spun cotton, 4.2 oz.  
* **Variants** – 3 colors (Black, Heather Navy, White) × 5 sizes (S–2XL).  
* **Pricing** – Base cost $9.85; retail $24.99 gives a $15.14 margin after platform fees.  
* **Pinterest** – Create a board “AI Agent Apparel”, pin the mock‑up, add 5‑keyword rich description (e.g., “AI art tee, neural network graphic, coder gift”). Schedule 2 pins per week using Tailwind’s bulk uploader.  

## 6. Track and iterate  
* **Metrics** – Click‑through rate (CTR) > 1.2 % and repin rate > 0.4 % after 30 days signal a winner.  
* **A/B test** – Swap the accent color or copy line on the next batch; keep the same vector file to isolate the variable.  

---

### One honest trade‑off  
AI generators excel at rapid ideation, but they **cannot guarantee clean vector edges** on complex gradients or fine line work. I still spend a non‑trivial amount of time (≈ 10 min per design) manually simplifying paths and converting to spot colors. If you need a fully hands‑off pipeline, you’ll either accept a higher print‑error rate or invest in a dedicated vector‑cleanup script.  

---  

**Bottom line:** Combine a tight prompt framework, a disciplined vector cleanup routine, and a repeatable pin‑creation template. The result is a small, high‑margin tee line that consistently earns organic traffic on Pinterest without chasing trends.
