# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Sell

I run a print-on-demand tee shop, and for a long time I was the bottleneck. I would sketch ideas, hunt for fonts, and tweak colors until a single design ate an entire afternoon. Then I built a small stack of AI agents to handle the repetitive parts of the workflow. Here is the exact system I use.

## The setup

I use three agents in a loose chain:

1. **Research agent** – A prompt I run through Claude that takes a broad niche (for example, "weekend fishing" or "office sarcasm") and spits out ten micro-angles with specific buyer intent. I pick the three with the clearest visual hook.
2. **Design agent** – Midjourney or Ideogram. I feed the research output into image prompts. I lock the aspect ratio at 4:5 for Pinterest pins and 1:1 for the tee file. I request bold outlines, flat colors, and no photorealistic shading because DTG printers handle solid fields better than gradients.
3. **Critique agent** – A second Claude prompt that reviews the generated image against print rules: minimum line weight, color count under six, transparent background ready, and text legibility at thumbnail size.

## The production steps

**Step 1: Generate the base art.**  
I run the design agent at 2048 x 2048 pixels. If the image passes the critique agent, I upscale it to 4500 x 5400 pixels at 300 DPI. That is the standard file size most print providers accept without quality loss.

**Step 2: Clean and vectorize.**  
I strip the background using remove.bg, then run the result through Vectorizer.ai to convert raster to SVG. I open the SVG in Illustrator or Inkscape to fix anchor points and convert any strokes to outlines. This step takes about eight minutes per design.

**Step 3: Build the Pinterest pin.**  
I open Canva, set a 1000 x 1500 pixel vertical canvas, and place the tee mockup on the right third of the frame. I leave the left two-thirds for a bold title and two or three lifestyle angles of the same design. I export as PNG at 72 DPI.

**Step 4: Publish and tag.**  
I upload the pin to Pinterest with a description that includes the niche keyword, the garment type, and the style (for example, "vintage fishing tee, unisex cotton, flat vector art"). I link the pin directly to the product page on my shop.

## Output numbers

With this agent stack, I produce roughly 20 finished tee designs per week, down from about four when I did everything by hand. My Pinterest click-through rate sits between 2 and 4 percent, which is consistent with standard print-on-demand benchmarks.

## The honest trade-off

The agents are strong at composition and style, but they routinely garble text inside the design. I still proofread every shirt manually before it goes live, which cuts my effective output by about half. If you are not willing to check each file by hand, you will upload misspelled shirts.

Start with one niche, run ten designs through the chain, and keep the two that survive the critique agent. Scale from there.
