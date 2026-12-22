# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I design print-on-demand shirts for a small shop, and for a long time the bottleneck wasn't ideas—it was turning an idea into a clean, print-ready file. Now I run a short agent loop that does most of that work, and I only touch the parts that need a human eye.

Here's the stack I actually use: Midjourney for the raw concept, a local ComfyUI workflow for upscaling and background removal, and a small custom agent I built in Python that handles the boring middle steps—resizing to 4500×5400 px at 300 DPI, centering the design, adding a 0.25-inch bleed, and exporting a PNG with a transparent background. The agent also names files using a slug of the prompt plus a seed number, so I can trace any shirt back to its source.

My workflow looks like this:

1. I write a niche prompt list—usually 20 phrases per niche, like "vintage motorcycle mechanic mascot, retro badge, limited colors."
2. The agent feeds each prompt to Midjourney through an API wrapper, collects the four variants, and scores them with a CLIP-based filter against a small set of reference images I actually sold before.
3. Anything above a 0.78 similarity threshold goes to ComfyUI for upscaling to 4× and matte removal.
4. The agent runs a print-check: contrast ratio, minimum line thickness (I reject anything with lines under 1.5 pt), and color count (I cap at 6 colors for DTG).
5. Survivors land in a review folder. I approve roughly 4 out of every 10, then upload to my POD platform.

The numbers that matter to me: a single design used to take about 45 minutes; now the agent produces a reviewed batch of 12 in about 90 minutes total, including my review time. My reject rate at the agent stage is around 60 percent, which sounds wasteful but is actually the point—better to kill weak designs before they hit a listing page.

The honest limitation: the agent cannot tell whether a design is culturally off, accidentally offensive, or too close to a trademark. I had one near-miss with a logo-like shape that looked like a real brand badge. So I keep a 10-minute manual trademark and sensitivity pass on every approved design. The agent speeds up the mechanical work; it does not replace taste or judgment.

If you try this, start with one niche and 20 prompts. Tune the CLIP threshold and line-thickness rule to your own shop's data before scaling up.
