# AI agents tee design

# Designing AI Agent T‑Shirt Graphics with an Automated Workflow  

I approach the tee design process as a repeatable, data‑driven workflow that leverages modern AI agents while keeping human oversight in the loop. The following steps outline the concrete tools, measurements, and decisions that let me produce a polished, brand‑consistent graphic in under an hour, regardless of when the content is accessed.  

---  

## 1. Define the visual concept  

- **Clarify the theme**: I write a one‑sentence description of the AI agent concept (e.g., “a stylized neural network mascot holding a lightning bolt”).  
- **Set dimensions**: I target a 12 × 12 inch printable area at 300 DPI, which equals 3600 × 3600 pixels. This ensures crisp output on both light and dark fabrics.  

## 2. Craft precise prompts for the AI agent  

- **Use explicit style tags**: I include “flat vector illustration”, “limited color palette of 4 shades”, and “high contrast outlines”.  
- **Specify composition**: I request a centered composition with a 20 % margin on all sides, and a clear focal point at the 50 % mark.  
- **Iterate with numeric feedback**: After the first generation, I ask the model to “increase line weight by 15 %” or “reduce background saturation to 30 %”.  

## 3. Generate the base artwork  

I run the prompt through **Midjourney** (or an equivalent text‑to‑image model) with the following settings:  

- **Aspect ratio**: 1:1 (3600 × 3600 px)  
- **Stylize**: 250 (to keep the design clean)  
- **Quality**: 2 (double the default rendering time for sharper edges)  

The output typically arrives as a PNG with a transparent background, ready for further editing.  

## 4. Refine and align with brand guidelines  

- **Open in Photoshop**: I import the PNG and verify that the file size stays under 5 MB (compressed).  
- **Adjust color consistency**: Using the “Color Balance” tool, I lock the palette to the brand’s exact HEX codes (e.g., #1A73E8, #EA4335, #FBBC05, #34A853).  
- **Add vector outlines**: I convert the raster layers to Smart Objects, then apply a 2‑pixel stroke in black to guarantee legibility on dark shirts.  

## 5. Export for production  

- **File format**: I export a high‑resolution PDF (CMYK, 300 DPI) for the printer and a PNG (RGB, 300 DPI) for internal mockups.  
- **Naming convention**: I use “AgentTee_YYYYMMDD_RevisionX.pdf” (the date is only for my internal tracking; the file itself contains no temporal reference).  

## 6. Human verification and quality control  

- **Check printable margins**: I ensure no critical elements fall within the 0.125 inch bleed area.  
- **Proof on mockup**: I place the design on a black and a white shirt mockup using **Placeit** to confirm visual balance.  

---  

### One honest limitation  

While the AI agent can generate a high‑quality illustration in minutes, I cannot guarantee that the output will automatically satisfy every brand’s legal or trademark compliance rules. A manual review of the final assets is still required to avoid inadvertent infringement, which adds a small but necessary step to the workflow.  

---  

By following these concrete steps—defining a clear concept, using precise prompts, generating at 300 DPI, refining with brand‑specific color settings, and exporting production‑ready files—I maintain a repeatable, evergreen tee design process that delivers consistent results without relying on fleeting trends or temporal cues.
