# AI agents tee design

## AI Agents Tee Design

I create tee designs by pairing a generative AI agent with manual refinement. The process is repeatable and works whether the article is read tomorrow or months later.

### Define the visual concept  
I start with a clear niche, such as “retro sci‑fi wildlife.” I write a one‑sentence description that captures the mood, subject, and style. This keeps the output focused and avoids vague prompts.

### Collect reference images  
I gather 5–7 high‑resolution images that illustrate the desired aesthetic. Sources include public‑domain archives, my own sketches, or royalty‑free libraries. I keep the files organized in a dedicated folder.

### Craft the prompt  
I build a prompt that specifies:  
- Subject and pose (e.g., “a stylized neon fox wearing a vintage astronaut helmet”)  
- Art style (e.g., “flat vector illustration”)  
- Color palette (e.g., “limited to teal and magenta”)  
- Composition rules (e.g., “centered, high contrast”)  

A sample prompt:  
```
Neon fox, side profile, vintage astronaut helmet, flat vector art, teal and magenta palette, high contrast, clean lines, minimal background
```  

I use Midjourney with the `--v 5` model and set the aspect ratio to 1:1 for square tee prints.

### Generate variations  
I run the prompt 12 times, each with a different seed value. This yields a range of styles while keeping the core concept consistent. I review the results and select the three strongest images.

### Post‑processing in Photoshop  
1. Import the chosen PNG into Adobe Photoshop.  
2. Resize the canvas to 12 × 12 inches at 300 DPI.  
3. Add a 0.125‑inch bleed around the edges.  
4. Adjust colors using Curves to ensure they meet CMYK print standards.  
5. Verify that the background is transparent; if not, use the Magic Wand tool to isolate the subject.  

### Export for print‑on‑demand  
I export the final file as a PNG with a transparent background, keeping the file size under 5 MB to satisfy most POD platforms. The file is named `design_001.png` for easy tracking.

### Upload and publish  
I log into Printful, select a unisex 100 % cotton tee, and upload the PNG. I set the retail price, add a short description, and publish the product. The same file can be reused for other products (hoodies, mugs) by adjusting the mock‑up template.

### Honest limitation  
AI agents can inadvertently incorporate copyrighted logos or trademarked characters. Each generated image must be manually scanned for IP issues, which adds roughly 10 minutes per design to my workflow. This trade‑off ensures legal safety but slows the overall turnaround.
