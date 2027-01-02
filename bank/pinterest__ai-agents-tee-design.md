# AI agents tee design

# AI Agent Tee Design: How I Build Wearable Concept Shirts From Prompt to Print

I started making agent-themed tees after a week where three different clients asked for "something with an AI robot on it" and every stock graphic I found looked like a 2019 clipart generator. So I built my own pipeline. It takes about 45 minutes per design from blank canvas to print-ready file, and the margin is roughly 11x material cost per unit at a 12-shirt minimum order.

Here is the exact workflow.

## The Concept Layer

Before I touch any software, I write a one-line brief. Something like "a calm, slightly smug robot holding a coffee mug, isometric, muted palette." That single sentence prevents the drift that ruins most AI shirt designs. Without it, you get impressive images that have no business on fabric.

I keep a running list of 40+ briefs in a plain text file. When one feels stale, I delete it. The list never exceeds 50 entries because anything beyond that is just hoarding prompts.

## Tool Stack

- **Midjourney v6** for the base illustration. I use `--ar 4:5` for front prints and `--ar 1:1` for chest logos. Stylize set to 150, chaos at 20. Anything higher and the agent starts inventing background elements that bleed into the main subject.
- **Vectorizer.ai** to convert the raster output to SVG. I tried three other vectorizers and they all choked on the line art. This one handles the 3-4 color reduction cleanly.
- **Illustrator** for cleanup. I remove the background, simplify paths (Object > Path > Simplify, threshold 90%), and set up the artboard at 14x18 inches at 300 DPI. That is the standard full-front print size for most POD suppliers.
- **Coolors.co** for palette locking. I pick 3 colors max. More than that and screen printing costs explode. The third color is usually a highlight I could live without but include because it sells the design.

## The Production Step

I upload the finished file to my print partner's portal. Minimum order is 12 units per design variant. Setup fee is $35 per color, which is why I cap at 3 colors. At 12 shirts, the per-unit cost lands around $9.40. I price retail at $32. That is the 11x multiplier, though realistically after shipping and platform fees it nets closer to 6x.

## The Honest Limitation

The weakest link in this entire pipeline is the vectorizer. AI-generated images have micro-artifacts — stray pixels, soft edges, color halos — that look fine on screen and turn into jagged garbage when enlarged. About one in five designs fails the vector conversion step and I have to either hand-trace the illustration in Illustrator (adds 90 minutes) or scrap the concept. I have not found a way to eliminate that failure rate. It is just the cost of working with generated raster art at print scale.

If you are starting out, budget an extra evening per week for the designs that do not survive cleanup. That is the honest math.
