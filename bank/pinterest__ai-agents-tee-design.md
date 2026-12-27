# AI agents tee design

# AI Agents for T-Shirt Design

I design t‑shirt graphics using AI agents as part of an automated online‑earning workflow. Below is the exact process I follow, with the tools, settings, and numbers that keep the system running consistently.

## 1. Choose the AI image generator  
I run **Stable Diffusion XL** on a local workstation equipped with a 16 GB GPU. The web UI is accessed at `https://stablediffusionapi.com`. I set the default image size to **2048 × 2048 pixels** and enable the “high‑resolution fix” to avoid artifacts.

## 2. Craft the prompt  
My prompt template is concise and color‑focused:  
```
minimalist mountain silhouette, flat vector style, three‑color palette (navy, teal, white), high contrast, suitable for screen printing, no text
```  
I adjust the “guidance scale” to **7.5** and generate **5 variations** per request, using different random seeds.

## 3. Upscale and clean  
The raw outputs are upscaled with **Topaz Gigapixel AI** to **4000 × 4000 pixels** while preserving sharp edges. I then open the PNG in **Adobe Photoshop**, convert the mode to **CMYK**, and verify that the file is **300 DPI**. All layers are flattened, and the background is set to transparent.

## 4. Prepare for print‑on‑demand  
I export the final file as a **PNG with a transparent background** and upload it to **Printful**. The product is a unisex cotton tee (size M). I set the retail price at **$25** and configure the profit margin to **$12** per shirt. Printful automatically handles the DTG printing and shipping.

## 5. Automate the workflow  
Using **Zapier**, I connect the AI generation step to the Printful upload step. When a new prompt is approved, Zapier triggers the image upload, fills in the product details, and publishes the listing on my Shopify store. The entire chain runs without manual intervention.

## Honest limitation  
The main trade‑off is that AI‑generated artwork can feel generic to customers who expect a hand‑crafted aesthetic. While the system produces consistent quality, I must occasionally edit the design in Photoshop to add subtle hand‑drawn elements, which adds a manual step and reduces the “fully automated” claim.

By following these concrete steps — specific tools, exact pixel dimensions, defined color limits, and clear pricing — I maintain a repeatable, timeless t‑shirt design pipeline that can be published months from now without relying on any time‑bound references.
