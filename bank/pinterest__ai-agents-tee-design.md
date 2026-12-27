# AI agents tee design

## AI Agents Tee Design

I begin the design process by selecting a generative AI model that excels at illustration, such as Stable Diffusion 2.1. I configure the model with a canvas size of 3000 × 3000 pixels, which provides ample resolution for both digital preview and high‑quality print output. The inference settings are set to 30 steps with a CFG scale of 7.5, balancing creativity with adherence to the prompt.

**Step 1 – Define the concept**  
I write a concise prompt that specifies the theme, style, and key visual elements. For example: “minimalist tropical leaf pattern, flat vector style, limited to three colors, suitable for a unisex T‑shirt”. This clarity helps the model generate a focused composition.

**Step 2 – Generate the base image**  
I run the model and review the four sample outputs. I select the one that best matches the intended silhouette and color harmony. The chosen image typically has a resolution of 512 × 512 pixels at this stage.

**Step 3 – Upscale and refine**  
Using a dedicated upscaling tool such as Topaz Gigapixel AI, I enlarge the selected image to 3000 × 3000 pixels while preserving edge sharpness. After upscaling, I open the file in Adobe Photoshop. I adjust the color mode to CMYK, fine‑tune contrast, and ensure the three‑color palette meets print specifications. I also add a 0.125‑inch bleed around the edges to accommodate trimming.

**Step 4 – Prepare for production**  
I export the final artwork as a PNG file with a transparent background, set at 300 DPI. The file size is approximately 12 MB, which is well within the upload limits of most on‑demand printing services. I then upload the PNG to the printing platform, select a 12‑inch garment size, and confirm the mock‑up preview.

**Step 5 – Iterate if needed**  
If the AI‑generated pattern lacks specific detail — such as fine line work for a brand logo — I manually edit the vector layers in Illustrator, adding or modifying elements while preserving the original color scheme. This hybrid approach combines AI speed with human precision.

### Honest limitation / trade‑off  
The primary trade‑off is the AI’s difficulty handling fine text or intricate lettering. While the model can produce striking graphic motifs, it often blurs small typographic details, requiring me to add or adjust any text manually. This extra manual step adds time to the workflow but ensures the final tee meets branding standards.
