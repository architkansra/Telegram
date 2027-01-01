# AI agents tee design

# AI Agents for Tee Design: My Pinterest-to-Print Workflow

I use AI agents to generate t-shirt artwork, turn those files into print-ready listings, and drive traffic to them with Pinterest design pins. The system runs without me creating every illustration by hand, but it is not fully automatic. Here is the exact process I follow, the tools I use, and the numbers I track.

## 1. How I Set Up the Agent Workflow

I treat the AI agent as a junior designer, not a hands-off manager. My stack looks like this:

- **Image generation:** Midjourney or DALL-E 3 for the base artwork
- **Vector cleanup:** Adobe Illustrator or Inkscape to convert rasters to vectors
- **Background removal:** Remove.bg or Photoshop’s select-and-mask tool
- **Mockups:** Placeit or Canva Smart Mockups to place the design on a tee
- **Print fulfillment:** Printful or Printify connected to an Etsy or Shopify store
- **Pinterest distribution:** I design vertical pins in Canva and publish them to niche boards linked to the product page

I keep a spreadsheet with columns for niche, prompt, image URL, mockup link, listing URL, and Pinterest pin URL. That sheet is the backbone of the system. Without it, I lose track of which design is earning and which is dead weight.

## 2. The Design Process, Step by Step

**Step 1: Pick a narrow niche.**  
I do not design “funny t-shirts.” I design “vintage-style hiking tee for Pacific Northwest trail runners” or “minimalist line-art tee for home baristas.” Narrow niches perform better on Pinterest because pinners search for specific aesthetics, not generic categories.

**Step 2: Generate the base image.**  
I write prompts that specify style, composition, and absence of text. Example structure:  
`[subject], [style], [color palette], white background, flat vector, no text, no watermark, high contrast --ar 4:5 --v 6`

I generate 20 to 30 variations per niche. I keep the ones with clean edges and balanced negative space. I discard anything with messy linework or unintended text artifacts.

**Step 3: Vectorize and clean.**  
I import the chosen raster into Illustrator and run Image Trace, then manually delete stray anchor points. A clean vector scales to any tee size without pixelation. If the design has fine gradients that do not vectorize well, I save a 300 DPI PNG with a transparent background instead.

**Step 4: Build the mockup.**  
I place the vector on a blank tee mockup in Canva. I use a front-view unisex tee and one lifestyle shot (tee folded or worn). I export the mockup as a JPG at 2000 x 2000 pixels for the product listing.

**Step 5: Create the Pinterest pin.**  
Pinterest favors vertical images. I design pins at 1000 x 1500 pixels (2:3 aspect ratio). The pin shows the mockup on the left and a short benefit line on the right, such as “Lightweight cotton for trail mornings.” I add the product URL as the destination link.

**Step 6: Publish and board-organize.**  
I save the pin to a topic-specific board (for example, “Minimalist Tee Ideas” or “Coffee Lover Apparel”) and write a description using search phrases a pinner might type, not hashtags. I avoid stuffing the description with unrelated keywords.

## 3. Numbers I Track

- **Time per finished design:** About 25 minutes from prompt to
