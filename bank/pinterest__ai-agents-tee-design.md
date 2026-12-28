# AI agents tee design

# AI Agents for T-Shirt Design

I run my tee design shop through a chain of AI agents rather than drawing every graphic by hand. The system handles concept generation, image production, background removal, and listing prep while I focus on niche selection and Pinterest distribution. Here is the exact workflow I use, including the tools, file specifications, and the one trade-off you should know before starting.

## The Core Setup

I use three main agent roles:

1. **Research agent** – scans Pinterest and marketplace search bars for underserved tee niches (dog breeds + occupations, hobby-specific puns, local pride designs). It outputs a spreadsheet with 20–30 keyword phrases and estimated competition levels.
2. **Design agent** – generates image variations based on those keywords using Midjourney and Ideogram, then upscales and vectorizes the best options.
3. **Listing agent** – strips backgrounds, creates mockups, writes titles and tags, and pushes files to my print-on-demand provider.

My print-on-demand provider requires PNG files with transparent backgrounds at 4500 × 5400 pixels, 300 DPI, RGB color mode, and under 200 MB. I stick to those specs for every upload.

## Step-by-Step Process

### 1. Pick a narrow niche
Broad categories like "funny tees" are oversaturated. I target intersections instead: "gardening nurse," "left-handed guitarist," "vintage bookstore cat." I validate by typing the phrase into Pinterest search and checking whether the top pins have fewer than 50 repins and whether the linked products look like they were made in Canva.

### 2. Generate design concepts
I run prompts through an image model with these parameters:
- Style: flat vector, minimal detail, 2–3 colors max
- Background: none / transparent
- Subject centered, leaving 20% empty space around the edges for printing
- No text unless I plan to fix typography manually later

Example prompt structure: *"Flat vector tee design of a corgi wearing a chef hat, isolated on white background, minimalist, thick outlines, limited color palette, --no shading gradients photorealistic"*

I generate 40–60 variations per niche, then shortlist 5–8 that read clearly at thumbnail size.

### 3. Clean and vectorize
The design agent sends selected images to a background remover (I use Remove.bg or Photoshop’s select-subject tool), then I run them through a vectorizer so they scale without pixelation. I check the edges at 100% zoom to make sure there are no stray pixels or halo effects around the graphic.

### 4. Build Pinterest pins
Pinterest favors vertical images. I design pins at 1000 × 1500 pixels (2:3 ratio). Each pin contains:
- One hero mockup of the tee on a model
- A close-up crop of the design detail
- A short text overlay in a bold sans-serif font (under four words)
- My shop URL in the pin link field, not in the image

I upload pins to a dedicated board named after the niche. I write the board description and pin descriptions using the same keyword phrases from my research spreadsheet.

### 5. Publish and monitor
I sync the approved designs to my print-on-demand store, set the retail price roughly $10–$14 above the base cost, and enable automatic fulfillment. When a Pinterest user clicks through and buys, the order prints and ships without me touching it.

## Numbers I Track

- Designs generated per niche: 40–60
- Designs shortlisted per niche: 5–8
- Active listings I maintain per board: 12–20
-
