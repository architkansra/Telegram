# AI agents tee design

# Designing AI Agent T‑Shirt Graphics with Automated Workflows

## My Workflow Overview

I begin by sketching a brief on a plain sheet of paper, noting the core concept, color palette, and any brand guidelines. The brief usually contains three key constraints: a single focal element, limited color count, and a maximum of two text lines.

## Prompt Creation

I feed the brief into a custom prompt generator built with LangChain. The generator outputs a list of five prompt variations, each structured as:

```
[subject] in [style], [color palette], flat vector, 12×12 inches, 300 DPI, high contrast, clean lines
```

I run each variation through Midjourney, using the default settings. The API cost per image is approximately $0.50, so a full cycle of five images costs about $2.50.

## Image Generation and Upscaling

The raw outputs average 1024×1024 pixels. I upscale each image with Gigapixel AI to 3000×3000 pixels, preserving detail for print. This step costs roughly $0.20 per image.

## Refinement in Graphic Software

I import the upscaled PNG into Adobe Photoshop. I perform the following actions:

- Convert the image to a 300 DPI document sized 12×12 inches.
- Use the Pen Tool to trace the main silhouette, creating a vector layer in Adobe Illustrator.
- Separate colors into individual layers, limiting the palette to four spot colors for screen printing.
- Add any required text using a bold sans‑serif font, ensuring the text remains legible at 1‑inch height.
- Export the final file as a layered PSD and as a flattened PNG with a transparent background.

## Printing Preparation

For direct‑to‑garment (DTG) printing, I verify that the PNG has a minimum of 300 DPI and that the file size stays under 10 MB. For screen printing, I export separate CMYK PDFs for each spot color, each set to 300 DPI and 12×12 inches.

## Concrete Numbers and Tools

- Canvas size: 12×12 inches at 300 DPI → 3600×3600 pixels.  
- Prompt variations: 5–7.  
- API cost per image: $0.50.  
- Upscaling cost per image: $0.20.  
- Total material cost per design: roughly $3.00.  
- Software stack: LangChain (prompt generator), Midjourney (image generation), Gigapixel AI (upscaling), Photoshop (raster editing), Illustrator (vector tracing), Adobe Bridge (file organization).  

## One Honest Limitation

The AI‑generated artwork often leans toward a generic aesthetic that can feel derivative. While the automation speeds up concept creation, I must spend additional time hand‑tweaking details in Photoshop to achieve a distinctive look, which adds roughly 30 % to the overall workflow time.

## Trade‑off Summary

Automation reduces the initial brainstorming phase from hours to minutes and cuts material costs, but the trade‑off is the need for manual refinement to avoid generic results and to meet specific brand standards.
