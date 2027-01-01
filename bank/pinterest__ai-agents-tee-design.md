# AI agents tee design

# AI Agent T-Shirt Design: My Pinterest Print-on-Demand Workflow

I design t-shirts using AI agents and sell them through print-on-demand, with Pinterest as the primary traffic source. I do not sketch every shirt by hand, and I do not hold inventory. My system generates the art, preps the files, builds the mockups, and schedules the pins so the designs keep working long after I upload them.

Here is the exact workflow I use, with the tools and numbers I rely on.

## Step 1: Pick a Niche With Searchable Demand

Before any design work, I validate the idea on Pinterest. I search for broad terms like "minimalist tee" or "vintage graphic t-shirt" and look at the related search bubbles. I save ten pins from competitors into a private board, then note which styles repeat. I only move forward if I see at least five high-engagement pins using similar layouts.

I keep a spreadsheet with three columns: niche keyword, monthly search estimate, and competition level. I target micro-niches such as "retro camping tee" or "minimalist archery shirt" rather than generic categories like "funny t-shirt."

## Step 2: Generate the Base Art With an AI Image Tool

I use Midjourney for illustrated graphics and Ideogram when the design needs clean text inside the artwork. For every concept, I generate between 20 and 30 variations.

Example prompt structure I reuse:

> flat vector illustration of a pine tree silhouette inside a circle, white background, minimalist t-shirt graphic, bold outlines, no shading, --ar 4:5 --v 6 --stylize 150

I select the strongest three variations, then upscale them to at least 4500 by 5400 pixels at 300 DPI. This resolution works for direct-to-garment printing on most POD platforms without pixelation.

## Step 3: Let an AI Agent Handle the Repetitive Prep

I connect my image generation to a simple AI agent workflow that runs the boring steps automatically. The agent receives the selected image files and performs these tasks:

- Removes the background using an API-based remover so the art has a transparent PNG layer.
- Checks color mode and converts files to sRGB.
- Creates three colorway versions of the same design: one for light shirts, one for dark shirts, and one for heather gray.
- Names each file using a consistent convention: niche-date-designnumber-colorway.png.

This agent saves roughly 20 minutes per design. Without it, I would spend hours manually removing backgrounds and resizing files for every shirt color.

## Step 4: Build Mockups at the Correct Print Area

I place the final art onto a blank tee template using Photoshop smart objects. My standard print area is 12 by 16 inches centered on the chest. I create mockups in four shirt colors: black, white, navy, and heather gray.

For Pinterest, I do not use lifestyle photos with models unless I have the rights. I use clean flat-lay mockups with the tee folded next to a coffee mug or notebook. This keeps the focus on the design and avoids model-release complications.

## Step 5: Design the Pinterest Pin

Pinterest favors vertical images. I design every pin at 1000 by 1500 pixels.

My layout formula:

- Left side: full tee mockup at a slight angle.
- Right side: zoomed-in detail of the graphic.
- Bottom: a thin bar with my shop name in a clean sans-serif font.
- Overlay text: no more than four words, such as "Minimalist Mountain Tee."

I save two versions of each pin: one with text overlay and one without. The text
