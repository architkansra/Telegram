# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I run a small print-on-demand store on the side. For about two years I was doing everything by hand — browsing trends, sketching concepts, cleaning up files in Illustrator, uploading to Printify. It worked, but it capped out at maybe six designs a month. The bottleneck was never the printing. It was the design throughput.

About eight months ago I started wiring AI agents into the front half of that pipeline. I now ship roughly thirty designs a month with less active hours than I used to spend on six. Here is the exact stack and workflow, including the part that still bites me.

## The stack

Three tools do the heavy lifting. I use Midjourney for initial image generation because its aesthetic range fits apparel better than most alternatives. I use a custom agent built in LangChain that takes a niche brief, expands it into twenty to thirty prompt variations, runs them in parallel, and scores outputs against a checklist. Then I use Vectorizer.AI to convert the winners into clean vector files before sending anything to Printify.

The agent is the piece that changed everything. Without it I was the bottleneck on prompt ideation. I would sit there thinking of angle after angle. Now I hand it a brief like "retro arcade games, 80s color palette, 12 to 35 demographic" and it returns a structured set of prompts organized by sub-theme — joystick illustrations, pixel character portraits, high-score typography, cabinet silhouettes.

## The workflow step by step

1. I pick a niche the night before. Not too broad. "Coffee lovers" is too wide. "Sleep-deprived nurses who drink cold brew at 3am" is workable.

2. I write a one-paragraph brief for the agent. Tone, subject matter, color restrictions, what to avoid. The avoid list matters more than you would think. I always exclude gradients that print muddy, text under 14pt equivalent, and anything that reads as a trademark.

3. The agent generates thirty prompts and runs them. I usually get two to four usable images per batch. That sounds low but thirty prompts takes four minutes of my time, not four hours.

4. I download the winners into a folder and run them through Vectorizer.AI. This step is non-negotiable. Print-on-demand platforms need vector or high-res raster with transparent backgrounds, and raw Midjourney outputs are neither.

5. I do a manual cleanup pass in Illustrator. Ten to fifteen minutes per design. Mostly fixing line weights, removing artifacts, and making sure the design reads at 200 percent zoom because that is roughly how it will print on a shirt.

6. Upload to Printify, write the listing title and description, set pricing, publish.

## Numbers that matter

My average design session now takes about ninety minutes start to finish for a batch of eight to twelve designs. That is roughly twelve minutes per design. Before the agent, I was averaging forty-five minutes per design and most of that was prompt ideation and iteration.

My best month was forty-one designs published. My worst was eleven. The difference was almost always niche selection, not agent performance. A bad niche kills the batch regardless of how good the images are.

Printify handles fulfillment and I never touch inventory. Margins run between thirty and forty-two percent depending on the garment. T-shirts at $24 retail with $11 base cost and shipping absorbed into the price. Hoodies run higher margins but lower volume.

## The honest limitation

Here is the part I do not see people talk about. The agent is good at volume and bad at taste. It will happily generate thirty technically competent designs that nobody wants to wear. The scoring rubric I built catches technical failures — low contrast, off-center composition, text legibility — but it cannot tell me whether a design is actually funny or emotionally resonant.

I lost money on a batch of twelve designs in my second month using this system. Every image was clean, vectorized, and well-composed. None sold. The niche was off and the concepts were generic. The agent did not protect me from that. It just helped me fail faster.

So the real skill is still upstream. Picking the niche. Writing the brief. Knowing your customer well enough to say "this will land" or "this will not." The agent amplifies whatever judgment you bring to it. Good judgment scales. Bad judgment scales too.

## What I would tell someone starting

Spend your first month on niche research and customer definition before touching any generation tool. Build the agent second. The tool is not the moat. The understanding of who wears the shirt is.

Start with ten designs in one niche, not fifty across five. Watch which ones sell and why. Then let the agent replicate the winning pattern.

The pipeline is real and it works. But it works because the human in the loop still has taste.
