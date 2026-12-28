# AI agents tee design

# How I Use AI Agents to Design T-Shirts for Pinterest Print-on-Demand

I run a print-on-demand t-shirt operation where AI agents generate the artwork and Pinterest pins drive the traffic. I do not hire designers, and I do not manually draw every graphic. The system works because I treat the AI like a junior production assistant: I give it strict parameters, review the output, and only publish what passes a quality filter.

Here is the exact workflow I use, including the tools, file specifications, and numbers I track.

## 1. Pick a niche with Pinterest search volume

Before I generate anything, I verify demand on Pinterest. I type a broad phrase into the search bar—examples include "camping gifts for nurses," "funny cat owner shirts," or "minimalist hiking tee"—and look at the suggested tags that drop down. I save three to five pins from each search to a secret board to study the color palettes and text layouts.

I only enter niches where I can find at least 20 pins with repin counts visible in the hundreds. If the search results are empty or dominated by large retail brands, I skip it.

## 2. Generate the base artwork with an AI agent

I use Midjourney for most illustrations, though Leonardo.ai works as a backup when I need faster iterations. My standard prompt structure is:

```
/imagine prompt: [subject], flat vector illustration, isolated on white background, minimal detail, [color palette] colors, no shading, no gradient, --no text, letters, watermark, photorealistic, 3d render --ar 4:5 --v 6
```

I run 15 to 25 variations per niche. From that batch, I usually keep two or three designs that have clean lines and enough negative space to print well on fabric.

If the design needs text, I do not rely on the image generator to spell it correctly. I generate the graphic without text and add the lettering later in Canva using a licensed font.

## 3. Clean and vectorize the file

Raw AI output is rasterized and often includes fuzzy edges. I upload the chosen image to Vectorizer.ai or open it in Adobe Illustrator and use Image Trace with the "Sketched Art" preset. I expand the paths, delete the white background, and export a transparent PNG at 300 DPI.

For print-on-demand, I keep the file under 25 MB and ensure the design area is at least 4500 x 5400 pixels so it prints clearly on a standard adult tee.

## 4. Build the product mockup

I place the cleaned PNG onto a blank t-shirt template in Canva Pro using the smart mockups feature. I check the design on at least two shirt colors—usually white and one dark shade like navy or black—to confirm the contrast holds up.

I save the mockup as a JPG at 1000 x 1500 pixels, which is the standard 2:3 aspect ratio for Pinterest pins.

## 5. Design the Pinterest pin

I do not pin the raw product mockup alone. I create a pin image in Canva with three layers:

1. Background: a solid color or subtle texture that matches the niche
2. Center: the t-shirt mockup
3. Text overlay: a short phrase in bold, readable font (e.g., "Nurse Life" or "Camping Vibes")

I export the final pin as a PNG, upload it to Pinterest, and link it directly to the product page on my print-on-demand store. I select a relevant board, write a description using the same keywords I found in step one, and set the destination URL.

## 6. Connect to print-on-demand and schedule

I use Printful connected to an
