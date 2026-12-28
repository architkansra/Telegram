# AI agents tee design

# How I Build a T-Shirt Design Pipeline With AI Agents

I run a print-on-demand t-shirt operation, and for the last two years I have used AI agents to handle the production side of my design workflow. I do not sketch every shirt by hand anymore. Instead, I set up autonomous agents to generate concepts, process files, and prepare listings while I focus on niche research and quality control.

Here is the exact system I use, including the tools, file specifications, and the one trade-off you should know before you start.

## Step 1: Pick a Niche With Search Demand

Before I open any AI tool, I validate the niche. I use keyword research tools like eRank or Marmalead to find phrases with steady search volume and manageable competition. Good evergreen niches include pet memorial designs, occupation-specific humor for nurses or teachers, and hobby-based graphics for fishing or camping.

I look for keywords with at least 1,000 monthly searches and fewer than 500 competing listings. I save 10 to 15 validated phrases in a spreadsheet before I generate a single image.

## Step 2: Generate Design Concepts With AI Agents

I use Midjourney for illustration-based designs and Ideogram when I need clean typography inside the graphic. My standard prompt structure is:

```
/imagine prompt: [niche-specific subject], minimalist vector style, flat colors, white background, no text, no shading, t-shirt graphic design --ar 4:5 --v 6
```

I run batches of 50 variations per niche. The AI agent handles the repetition; I review the output and flag the strongest 5 to 10 concepts. I do not use every image the agent produces. I keep only designs with clean lines, balanced composition, and clear subject matter that reads at thumbnail size.

## Step 3: Clean and Format the Files

Raw AI output is rarely print-ready. I run every selected image through these steps:

1. Upscale to at least 4500 x 5400 pixels using an AI upscaler.
2. Remove the background with Remove.bg or Photoshop’s select subject tool.
3. Save as a transparent PNG at 300 DPI in sRGB color space.
4. Check the file size; I keep it under 25 MB for most print-on-demand platforms.

I store the finished files in a folder named by niche and upload date, so I can re-list them later without regenerating.

## Step 4: Create Pinterest Pins and Mockups

For Pinterest, I build vertical pins at 1000 x 1500 pixels. I place the cleaned PNG over a flat-lay mockup using Canva or Placeit. I add a short headline in a bold sans-serif font, keeping the text outside the center of the image so Pinterest’s algorithm does not suppress it.

I link each pin directly to the product listing on my store. A single design usually gets three pin variations: one close-up of the graphic, one lifestyle mockup, and one text-focused pin with the niche keyword.

## Step 5: Upload to Print-on-Demand

I upload the PNG to Printful or Printify, connect it to my store, and set the retail price. I typically price standard tees between $24.99 and $29.99, depending on the base cost and niche. I enable auto-fulfillment so orders print and ship without manual intervention.

I track each design for 30 days. If it gets zero sales, I retire it and replace it with a new concept from the same niche batch.

## The Honest Limitation

AI agents are fast, but they are not reliable with text. If your design includes words, slogans, or dates, you will spend more time fixing
