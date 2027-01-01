# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Sell

I run a print-on-demand tee shop where the design work is handled by a small team of AI agents. I do not draw every graphic myself. Instead, I set up a loop where one agent finds underserved niches, another writes image prompts, a third cleans up the files, and a fourth drafts the listing copy. I review the output, approve what looks right, and push it to my store. The whole system runs without me touching a tablet or hiring a freelance designer.

Here is the exact workflow I use, with the tools and numbers I track.

## 1. Niche research agent

I start by feeding a keyword seed into an AI agent connected to search data. The agent returns 30 micro-niches with estimated monthly search volume and competition scores. I look for niches under 5,000 competing results on Etsy but with at least 800 monthly searches.

Recent winners in my spreadsheet include:
- vintage botanical illustrations for chemistry teachers
- minimal line art of specific dog breeds with job titles
- sarcastic accounting puns for tax season

I pick three niches per batch and move them to the design agent.

## 2. Design generation agent

The design agent writes Midjourney prompts using a fixed template:

```
/imagine prompt: flat vector illustration of [subject], centered composition, white background, bold clean lines, t-shirt graphic, no text, no shading, minimalist --ar 4:5 --stylize 150 --v 6
```

I run 12 variations per niche. From those, I select two concepts that have clear silhouette readability at thumbnail size. I upscale the chosen images to 4,000 pixels on the longest side.

## 3. File cleanup agent

Raw AI output usually needs background removal and edge cleanup. I run the PNG through Remove.bg, then open it in Adobe Illustrator to run Image Trace with the "Sketched Art" preset. I expand the paths, delete stray anchors, and export a transparent PNG at 300 DPI.

The file size stays under 20 MB, which is the upload limit for most print-on-demand platforms.

## 4. Mockup and listing agent

I place the cleaned graphic onto a heather gray unisex tee mockup in Canva using the smart mockup plugin. I export three angles: front view, flat lay, and detail crop.

A separate agent writes the listing package:
- 5 title variations under 140 characters
- 13 tags using long-tail phrases
- a 150-word description highlighting fabric weight and fit

I paste the copy into Printify, connect the product to my Etsy listing, and set the retail price.

## 5. Pricing and profit math

My base cost for a standard cotton tee through Printify is around $9.50. I list the shirt at $27.99. After Etsy fees, transaction fees, and Printify production, I net roughly $11.50 to $13.50 per shirt.

I produce about 15 finished designs per week. Each design takes roughly 20 minutes from agent prompt to live listing. At that volume, I add roughly 60 new SKUs to my store every month without increasing my labor hours.

## The honest limitation

AI agents struggle with text inside designs. If I want a shirt that says "Senior Dog Dad" in a specific font, the image generator usually misspells words or warps the lettering. I have to add typography manually in Canva or Illustrator, which breaks the fully automated flow and adds about 10 minutes per design. For text-heavy shirts, I do not use the agent pipeline at all; I
