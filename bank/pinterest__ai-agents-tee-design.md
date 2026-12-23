# AI agents tee design

# How I Design AI Agent T-Shirts That Actually Sell

I sell graphic tees on three print-on-demand platforms, and the AI agent niche has been my most reliable seller for months. Not because the designs are clever, but because I stopped trying to make them clever. Here is the exact workflow I use, including the template, the colors, and the one mistake that cost me two weeks of dead listings.

## What "AI agent tee" actually means to a buyer

Buyers do not want a robot illustration. They want a shirt that signals they work with, build, or think about AI agents. The strongest sellers in my catalog are typographic: a short phrase plus a small mark. My best performer reads "I delegate to agents" in a monospace font with a tiny circuit-trace underline. It sells because it reads like an inside joke among engineers, not a novelty gag.

I tested illustration-heavy designs first. A cute robot face got 12 favorites and zero sales in 45 days. A minimal black-on-black phrase with one accent color got 34 sales in the same window. The lesson: treat these like dev culture merch, not tech illustration.

## My design stack

I work in three tools and refuse to add a fourth.

- **Figma** for layout, typography, and the final artboard at 4500 x 5400 pixels at 300 DPI. That resolution covers every blank in my catalog without rescaling.
- **Midjourney v6** for the occasional icon or motif, never for the whole shirt. I generate at `--ar 1:1 --v 6.0 --style raw`, then upscale with Topaz Gigapixel to 4x before dropping into Figma.
- **Kittl** for distressed texture overlays and mockup generation. The texture library is the only reason I keep the subscription.

I do not use Canva for finals. Its export compression softens thin strokes, and agent-themed designs rely on crisp hairline type.

## The template I reuse

Every design starts from the same Figma file. The artboard is 4500 x 5400. I place a 2-inch safe margin on all sides, which keeps text out of the print bleed zone on most blanks. The grid is 12 columns so I can center type quickly.

My color system is deliberately small:

- Base ink: `#0D0D0D` (near-black, not pure black, because pure black reads harsh on heather blanks)
- Accent: `#FF4D00` (a warm orange that pops on both white and black garments)
- Secondary: `#F2F2F0` (off-white for dark shirts)

I limit myself to two fonts. Primary is **JetBrains Mono** for the agent phrase. Secondary is **Inter** for supporting text like a small tagline under the main line. Pairing a monospace with a sans-serif does the heavy lifting of making the shirt feel technical without adding decoration.

## The five designs that carry my revenue

1. "I delegate to agents" with a circuit-trace underline, JetBrains Mono 700, accent orange.
2. "prompt → deploy" with a thin arrow, monospace, black ink on white.
3. A small badge reading "AGENT BUILDER" in all caps, distressed, placed left chest.
4. "human in the loop" on the back, large, with a small loop icon on the front left chest. This is my only two-placement design.
5. "my agent wrote this shirt" in italic Inter, which sells to a different buyer than the engineer crowd and rounds out the catalog.

Design 4 is the only one with front and back art. I charge $4 more for it and it still outsells the single-placement designs two to one.

## Mockups that convert

I stopped using the platform default mockups. They are flat and read as stock. Instead I photograph three blank shirts in my studio with even daylight, then composite my Figma export on top in Photoshop using the "multiply" blend mode on the design layer and a slight displacement map to follow the fabric folds. Total time per mockup is about 8 minutes. Conversion on my listings rose after the switch, though I will note that I cannot isolate that variable from seasonal demand, so take the correlation with appropriate caution.

## Pricing and blank selection

I use one blank for the entire line: a 6.0 oz cotton-poly blend, pre-shrunk, in black, white, and heather grey. Three colors, one fabric, one cut. This keeps my inventory mental model simple and means every design gets tested on identical fabric, so I can compare designs without confounding variables.

Price is $28 for single-placement, $32 for the front-and-back design. I tried $24 once to chase volume and it attracted buyers who returned shirts for fit complaints at a higher rate. At $28 the return rate is low enough that the margin holds.

## The limitation I want to be honest about

My designs are narrow. They speak to software engineers and adjacent technical roles. A buyer outside that world will not understand "human in the loop" as a phrase worth wearing. I have tried broadening the language twice, once with "AI handles the boring stuff" and once with a generic robot graphic, and both flopped. If you want a mass-market AI tee, this workflow is the wrong starting point. It is a niche play, and the niche is what makes the unit economics work at my volume.

## Quick checklist before you publish a listing

- Artboard at 4500 x 5400, 300 DPI
- Two-inch safe margin on all sides
- No more than two fonts
- Two colors maximum on the design itself
- Mockup photographed on a real blank, not a platform default
- Title and tags include the phrase "AI agent" plus the specific phrase on the shirt
- One listing per color per design, not one listing with color dropdowns, because separate listings rank better in search

That last point took me a year to learn. Separate listings, every time.
