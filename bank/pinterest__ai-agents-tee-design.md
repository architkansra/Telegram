# AI agents tee design

# AI Agents Tee Design: A Print-on-Demand Workflow That Actually Sells

I design t-shirt graphics around AI agent concepts for print-on-demand stores, and the ones that move are rarely the flashy "robot brain" illustrations. The best sellers look like clean, slightly nerdy diagrams that a developer would actually wear to a meetup. Here is the workflow I use end to end, plus the one mistake I kept repeating until I fixed it.

## The Concept Layer

An AI agent tee works when the graphic communicates one idea in under two seconds. My most consistent performers fall into three buckets:

- **Loop diagrams** — a simple circle with nodes labeled Plan, Act, Observe, Reflect. Four nodes, one arrow direction, no gradients.
- **Tool-use icons** — a small agent figure (I use a rounded square with eyes) holding or pointing at icons for browser, code, search, memory. Five icons max.
- **Prompt-style text** — a single line like `agent.run(task)` in a monospace font, sometimes with a blinking cursor block.

I avoid photorealistic robots, glowing brains, and anything that reads as "AI hype." Those get likes on social media and almost zero purchases.

## Tools and Specs

I build everything in Figma for layout, then export to Affinity Designer for cleanup. The print file spec I stick to:

- Canvas: 4500 × 5400 px (15 × 18 inches at 300 DPI)
- Color mode: sRGB for the upload, with a manual check against the printer's ICC profile
- Bleed: 0.25 inch on all sides, kept clear of critical text
- Safe zone: 12 × 14 inch inner rectangle for anything important
- Font minimum: 18 pt at final print size, which is roughly 75 px at 300 DPI

For the monospace look, I use JetBrains Mono at 600 weight. For diagram labels, Inter at 500. Both are free and have clean commercial licenses.

## Color Strategy That Prints Reliably

I limit every design to three colors: one background (usually a garment-matched mockup, never printed), one primary ink, one accent. On dark tees (black, navy, charcoal), I print white plus one accent — electric cyan or warm amber. On light tees, I print deep navy plus one accent. Going beyond three colors adds cost on screen-print and muddies DTG output.

A trick that saved me reprints: I convert the final design to grayscale and check that every element still reads. If two colors collapse into the same gray value, they will clash on certain fabric blends.

## The Layout Pass

Before exporting, I run through this checklist:

1. Squint test — can I read the main word or shape from arm's length?
2. Mirror flip — flip horizontal; text still legible means composition is balanced.
3. Edge check — nothing important within 0.5 inch of the print boundary.
4. Garment context — mockup on at least three body types and two sizes (S and 2XL) to catch stretching.
5. Tagline decision — if I add a tagline, it stays under 6 words and sits at least 1 inch below the main graphic.

## Mockups and Listing Images

I generate mockups in Printify's mockup generator, then refine lighting in Photoshop with a subtle shadow layer at 15% opacity. Each listing gets five images: front, back, detail, lifestyle, and a flat graphic on white. The flat graphic on white is the one Pinterest pins pick up best, so I make it the first image in the carousel.

## Pinterest Pin Design

For the pin itself, I use 1000 × 1500 px (2:3 ratio). The pin shows the flat graphic occupying the top two-thirds and a short text overlay at the bottom: the product name and one benefit, never more than 8 words. I use the same monospace font from the tee so the pin and product feel connected. Background is a solid brand color, not a photo, because photos compete with the graphic.

## The Honest Limitation

My biggest ongoing problem is sizing the graphic for women's fitted cuts. A design that looks centered on a unisex large can ride up and distort on a women's small due to the curved side seams. I now keep the main graphic inside a 10 × 10 inch square on the chest rather than using the full 12 × 14 safe zone, and I accept that the graphic looks slightly smaller on larger sizes. There is no single placement that flatters every cut, so I optimize for the median fit and document the compromise in my product notes.

## Quick Start Sequence

If I were starting fresh this month, the order would be:

1. Pick one concept from the three buckets above.
2. Sketch it on paper at thumbnail size first — if it fails small, it fails large.
3. Build in Figma, export, test on three garment colors.
4. Create five listing images plus one pin.
5. Launch with two colorways of the same graphic before designing anything new.

The discipline of repeating one graphic across colorways before inventing new ones is what keeps the catalog from bloating and keeps the Pinterest board looking cohesive.
