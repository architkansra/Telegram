# AI agents tee design

# How I Design T-Shirts with AI Agents (and Where I Still Hand-Finish)

I run a small print-on-demand shirt line, and AI agents have become the first pass in my design process. They do not replace my judgment. They compress the messy part: turning a vague idea into ten usable starting points in an evening instead of a week.

Here is the workflow I use, the exact constraints I give the tools, and the one place I never let automation touch the final file.

## The stack I actually use

- **Concept agent:** Claude or ChatGPT for briefs, naming, and variation lists
- **Image generation:** Midjourney for artwork, Stable Diffusion for repeatable styles
- **Layout and cleanup:** Adobe Illustrator for vector work, Canva for quick mockups
- **Production check:** Printful mockup generator and a 300 DPI PNG export check

I keep every project in one folder with four subfolders: `brief`, `prompts`, `raw`, and `final`. That alone saves me from losing the one good image in a sea of near-misses.

## Step 1: Write a one-page brief before prompting

I never start with "make a cool shirt." The agent needs a real constraint set. My brief template has five lines:

1. **Theme:** retro space camp, not just "space"
2. **Audience:** adults who like subtle nerd humor
3. **Placement:** full front 12" x 16" max print area
4. **Color limit:** 4 colors including black and white
5. **Avoid:** copyrighted characters, brand logos, photoreal faces

I feed that brief into the concept agent and ask for **12 distinct directions**, each with a one-sentence visual description and a short slogan idea. I usually keep 3 or 4.

## Step 2: Turn directions into controlled prompts

Midjourney rewards specificity. I use a prompt skeleton and only change the middle:

`/imagine prompt: [subject], [art style], [palette], [composition], [negative constraints] --ar 4:5 --v 6 --style raw`

Example for one of my space-camp shirts:

`/imagine prompt: retro space camp badge illustration, 1970s screen print aesthetic, burnt orange and cream on black, centered emblem with rocket and pine trees, flat shapes, no gradients, no text --ar 4:5 --v 6 --style raw`

I generate **16 images per direction**, then sort them into three buckets: usable, almost, and no. "Almost" is where the interesting accidents live, so I keep them in a separate folder and revisit them later.

## Step 3: Check print reality before falling in love

This is where many designs die, and that is healthy. My print rules:

- **Minimum line weight:** 0.75 pt after vectorization
- **Smallest detail:** no finer than 1/16 inch
- **Color count:** I design for 4-color screen print or one-color DTG
- **Safe zone:** keep critical art 1 inch inside the print boundary

If a generated image has wispy hair, tiny stars, or delicate gradients, I either simplify it or reject it. A design that looks great on a monitor but fails on fabric is not a design; it is a decoration.

## Step 4: Vectorize and clean by hand

I export the best raster image at the highest resolution available, place it in Illustrator, and trace it. Then I spend **20 to 45 minutes** per design on cleanup:

- Remove stray pixels and halos
- Rebuild curves with the pen tool
- Convert text to paths
- Reduce colors to the final palette
- Add a 2 pt outline for dark garments when needed

This is the honest limitation of my workflow: the AI gets me to 70 percent fast, but the last 30 percent is manual craft. If I skip cleanup, I get jagged edges, muddy colors, and returns.

## Step 5: Build mockups and test at small size

Before listing anything, I drop the final art into mockups for black, white, and heather gray tees. Then I shrink the design to thumbnail size. If the concept still reads at 2 inches wide, it has a chance on a Pinterest pin or a product page.

I also print one physical sample on the cheapest blank I can find. Fabric, drape, and ink texture change the read more than any screen preview.

## A prompt formula I trust

When I want consistency across a collection, I reuse this structure:

`[subject] + [era or style] + [palette with named colors] + [composition] + [production constraint] + [negative list]`

The production constraint is the secret. Phrases like "flat vector shapes," "screen print friendly," or "bold simplified forms" steer the output toward something I can actually use.

## Where I still say no to AI

- **Final typography:** I set all type myself. Generated lettering is often almost right, and almost right is unusable.
- **Trademark and IP checks:** I run reverse image searches and keep a written note of sources and influences. Automation cannot take legal risk for me.
- **Brand voice:** The agent suggests; I decide. The shirt has to sound like my shop, not a generic trend feed.

## The trade-off
