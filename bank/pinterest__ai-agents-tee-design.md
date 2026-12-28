# AI agents tee design

# Designing T-Shirts with AI Agents for Print-on-Demand

I run a small print-on-demand tee business and use AI agents to handle most of the design production. The system works because I treat the AI like a junior designer: it generates volume, and I apply the filter of taste and technical specs before anything goes live.

Here is the exact workflow I use, with the tools and numbers I rely on.

## Step 1: Pick a narrow niche

I do not design generic funny shirts. I target micro-niches where Pinterest search traffic is high but competition is thin. Examples include vintage botanical illustrations, specific dog breeds with job titles, or coding humor for particular programming languages.

I use an AI agent to generate 30 niche ideas in one prompt, then I cross-check each one on Pinterest by searching the niche term and counting how many pins have under 100 repins. Low engagement with high search volume signals an opening.

## Step 2: Generate the artwork

I use Midjourney for illustration-heavy designs and Ideogram when the shirt needs readable text. My standard prompt structure is:

- Subject: flat vector illustration, [niche-specific subject], minimal detail
- Style: isolated on white background, bold outlines, limited color palette of three colors
- Parameters: --ar 4:5 --stylize 150 --v 6

I generate batches of 24 variations per niche. From each batch, I usually select two or three designs worth refining.

## Step 3: Clean and export the files

AI output is rarely production-ready. I open the selected image in Adobe Illustrator and run Image Trace with these settings: Mode: Color, Palette: Limited, Paths: 80%, Corners: 20%, Noise: 5 px. I expand the trace, delete the white background, and manually fix any stray anchor points.

The final export settings are non-negotiable for print quality:

- File format: PNG with transparency
- Dimensions: 4500 x 5400 pixels
- Resolution: 300 DPI
- Color mode: RGB

## Step 4: Build the mockup

I place the design on a blank garment template using Canva Smartmockups or Placeit. For a standard unisex tee, I size the print area to 10 x 10 inches for a front chest placement. I export the mockup as a JPG at 2000 x 2000 pixels.

## Step 5: List and automate fulfillment

I upload the PNG to Printify, connect it to a Shopify store, and set the retail price so I keep between $6 and $8 profit per shirt after base cost and platform fees. I write the product title using the niche keyword plus a descriptive phrase, and I write the description in under 100 words.

## Step 6: Create the Pinterest pin

Pinterest is my main traffic source, so every design gets a dedicated pin. I use a vertical 1000 x 1500 pixel template in Canva. The left third holds the mockup image, and the right third holds the product title in a bold sans-serif font. I link the pin directly to the product page and add three niche-relevant tags in the pin description.

I schedule pins to go out across different boards rather than posting them all at once. I aim for ten new designs per week, which produces roughly forty pins per month across all boards.

## The honest limitation

AI image generators still struggle with clean typography, symmetrical text, and complex hand gestures. I spend roughly 20 minutes per design fixing text or redrawing small elements in Illustrator before the file is upload-ready. If you expect fully automated, zero-touch design, this system will disappoint you
