# AI agents tee design

# AI Agent‑Powered Tee Design

I build t‑shirt graphics by pairing a generative AI agent with my own visual refinement process. Below is the exact workflow I follow, the tools I use, and the trade‑off I keep in mind.

## 1. Define the canvas and resolution  
- Set the working size to **4500 × 5400 px** (the standard print‑ready dimension for a full‑bleed tee).  
- Choose **300 dpi** to ensure crisp output on both light and dark fabrics.  

## 2. Choose the AI agent and prompt structure  
- I use **Midjourney V5** for its strong stylization control.  
- My prompt template is:  

```
A minimalist [theme] illustration for a t‑shirt, flat vector style, limited to 3 colors, centered composition, no text, high contrast, suitable for screen printing.
```  

- I replace **[theme]** with the specific concept (e.g., “mountain silhouette”, “retro cassette”).  

## 3. Generate multiple variations  
- I run the prompt **12 times**, adjusting only the theme word each iteration.  
- Each generation yields a **1080 × 1080 px** preview; I upscale the two most promising results to the full canvas size.  

## 4. Select and refine  
- I open the upscaled PNGs in **Adobe Photoshop**.  
- I isolate the main shapes on separate layers, adjust hue/saturation to match my brand palette (typically **Cyan #00B4D8**, **Magenta #FF6F61**, **Black #000000**).  
- I export the final artwork as a **PNG with transparent background** at **300 dpi**.  

## 5. Prepare for production  
- I upload the PNG to **Printful** and use their mock‑up generator to preview the design on both white and black tee templates.  
- I verify that the critical elements stay at least **1 inch** away from the seam line, as required by most print‑on‑demand services.  

## 6. Test print and iterate  
- I order a single sample from Printful, receive the shirt, and compare the printed colors to my on‑screen proof.  
- If the colors shift, I tweak the palette in Photoshop and re‑export.  

## Honest limitation / trade‑off  
The AI agent can produce highly stylized artwork that may not align with my brand’s minimalist voice, requiring additional manual clean‑up. This extra step adds roughly **1–2 hours** to the overall design cycle, but it ensures the final tee reflects my aesthetic standards.  

By following these concrete steps — precise canvas settings, a repeatable prompt framework, disciplined layer work, and a final production check — I create t‑shirt designs that remain viable regardless of when the content is accessed.
