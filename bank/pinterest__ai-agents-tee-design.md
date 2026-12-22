# AI agents tee design

# AI Agents Tee Design: A Practical Workflow for Print-Ready Graphics

I sell print-on-demand shirts and use AI agents as a fast concept partner, not as the final designer. The reliable workflow is simple: let the agent explore directions, then force every design through a strict human cleanup pass before it reaches a printer.

## 1. Write a one-sentence brief before prompting

I start with a constraint sentence like this:

> Retro robot mascot for an AI productivity brand, 3-color screen print, soft vintage palette, centered chest graphic.

That sentence carries four decisions at once: subject, audience, print method, and color count. If a brief lacks one of those, the agent fills the gap with generic choices, and generic shirts do not sell.

I keep the brief to one sentence because longer briefs create muddy prompts. For a first batch, I usually choose 3 to 5 concepts and reject anything that needs more than 4 colors.

## 2. Generate 4 directions, not 40

I ask the agent to produce 4 distinct visual directions from the same brief. For example:

1. Mascot illustration with bold outline and flat fills
2. Minimal line-art robot with negative space
3. Badge layout with icon, arc text, and border
4. Abstract circuit pattern shaped like a T-shirt graphic

Then I pick one. The discipline is important: 40 options create decision fatigue, while 4 options keep the project moving. I save the rejected directions in a folder because they often become useful for the next product.

## 3. Lock the palette to 3 or 4 colors

I do not accept a full-color AI image and call it finished. I reduce it to a small palette before vector cleanup. A common palette I use is:

- `#1F2937` for outlines and dark detail
- `#F59E0B` for the main accent
- `#F8F5EE` for light fills
- `#7C3AED` only when a second accent is needed

Three colors are easier to screen print, cheaper to proof, and clearer at small sizes. If the design only works with gradients, I convert it to a halftone pattern rather than sending a full-color file to a printer.

## 4. Handle typography separately

I never let an AI model be the final source for readable text. Even good models can warp letters, misspell words, or create fake typefaces. I generate the illustration, then add text in Illustrator using licensed fonts.

A practical font pairing I reuse often:

- Headline: a heavy sans serif at 24 pt to 36 pt
- Supporting line: a clean condensed sans at 12 pt to 16 pt
- Minimum stroke weight: 0.75 pt after scaling to final print size

For a standard adult chest print, I design the full graphic at 15 inches wide. If text is smaller than 0.25 inches tall, I simplify it or remove it.

## 5. Convert to vector and clean by hand

This is the step that makes the design printable. My cleanup checklist:

- Run image trace at a high threshold, then expand
- Delete stray points, tiny islands, and broken paths
- Convert all strokes to filled shapes
- Combine overlapping paths where possible
- Keep total path count low enough that the file stays responsive in Illustrator
- Check the design at 25 percent zoom; details that disappear there are too small

I also flip the artwork horizontally and inspect it. Flipping reveals crooked alignment and uneven spacing that the eye accepts when looking at the normal orientation.

## 6. Match
