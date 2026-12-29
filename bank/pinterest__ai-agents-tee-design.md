# AI agents tee design

# AI Agents for T-Shirt Design: My Print-on-Demand Workflow

I upload a new tee design to my shop every three days, and most of the concept work is handled by an AI agent before I ever open a design file. I run a print-on-demand store that sells graphic tees through a fulfillment partner, and I use Pinterest as the top of my funnel. Here is the exact system I use, with the tools, numbers, and steps I follow.

## Step 1: Pick a narrow niche first

I do not start with a broad idea like "funny shirts." I start with a specific audience and a specific problem. Examples from my own shop include "left-handed guitar players," "weekend beekeepers," and "night-shift nurses." A narrow niche makes the AI prompts easier to write and the Pinterest pins easier to target.

I validate demand by searching Pinterest and marketplace best-seller pages for that niche. If I see at least three to five listings with visible engagement and consistent visual themes, I proceed.

## Step 2: Generate the design concept with an AI agent

I use an image-generation AI agent to produce the base artwork. My current setup uses Midjourney for illustrated styles and Ideogram when the design needs legible text inside the graphic.

My standard prompt structure looks like this:

```
/imagine prompt: vector flat illustration of [niche object], minimal detail, bold outlines, isolated on white background, t-shirt graphic design, --ar 4:5 --v 6 --style raw
```

I generate four variations per concept. From those four, I select one or two candidates and run a second pass with variations to refine line weight and composition. The whole concept phase takes me under ten minutes per design.

## Step 3: Clean and prep the file for print

AI output is usually a raster image at screen resolution, which is not suitable for garment printing. I run the selected image through Vectorizer.ai to convert it to SVG, then open it in Adobe Illustrator to:

- Remove stray pixels and background artifacts
- Check that lines are at least 1 pt thick so they survive screen printing or DTG
- Convert all text to outlines
- Save as a transparent PNG at 300 DPI, sized at 12 x 16 inches for adult tees

If I skip the vector cleanup step, the print comes out fuzzy or with a visible box around the graphic.

## Step 4: Build the mockup and Pinterest pin

I create two assets from the same finished design:

1. **Product mockup** for the store listing. I use Smartmockups or PlaceIt to place the design on a blank Gildan Heavy Cotton tee. I export a front-view mockup and a lifestyle mockup.
2. **Pinterest pin** for traffic. I design this in Canva at 1000 x 1500 pixels (the standard 2:3 vertical ratio). I place the tee mockup on the left third of the pin and add a bold text overlay on the right third using a readable sans-serif font. I include the niche keyword in the overlay text and again in the pin description.

## Step 5: List and price the product

I upload the PNG to my print-on-demand provider (I use Printful, but Printify works the same way). I select the unisex heavy cotton tee, set the print area to the chest, and assign the design to white, black, and heather gray colorways.

My pricing formula is:

- Base product cost: $11.50 – $14.50 depending on size and color
- Retail price: $27.99
- Estimated profit per sale: $13.00 – $16.00 before ad spend

I do not list a design until the
