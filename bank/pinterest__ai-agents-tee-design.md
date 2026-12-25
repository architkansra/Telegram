# AI agents tee design

# Designing AI Agents T-Shirts: A Practical Workflow

I design and sell print-on-demand tees built around AI agent themes, and the gap between a cool concept and a shirt that actually prints cleanly is wider than most generators suggest. Here is the repeatable workflow I use to go from prompt to finished garment without wasting mockup credits.

## Start with a concrete agent persona, not a buzzword

Vague prompts like “AI robot” produce cluttered art that looks like clipart. I pick one agent persona per design: a research assistant with a magnifying glass, a coding agent with a terminal cursor, or a scheduling agent with a calendar grid. One character, one prop, one environment. That constraint keeps the composition readable at thumbnail size on Pinterest and at arm’s length on a shirt.

## Generate the base art at print resolution

I render in Midjourney at 1024x1024 with the `--ar 1:1` flag, then upscale to 4096x4096 using the built-in upscaler. For tees, I target a final design area of roughly 18x18 inches at 300 DPI, which is 5400x5400 pixels, so I add a second upscaling pass in Topaz Gigapixel when the base is softer than expected. I always request a transparent background variant or plan to knock out the background in Photoshop with Select Subject, because DTG printers choke on busy backdrops.

## Fix the text problem before it reaches the printer

AI image generators misspell words like “Assistant” and “Autonomous” with alarming consistency. I generate any text-free art first, then add lettering in Illustrator using a font with clean vector outlines. My go-to is Inter Bold at 24pt for slogans and a monospace like JetBrains Mono at 16pt for terminal-style captions. This adds ten minutes per design but eliminates the single most common reason a shirt gets rejected by the print provider.

## Build the file for the press, not for the screen

I convert everything to sRGB, flatten to one layer, and save as a PNG with transparency. I keep the design within the safe print zone: 14 inches wide for standard adult tees, 12 inches for youth. I add a 0.25-inch inner margin between the art edge and the garment seam. Bright colors get desaturated roughly 10% because DTG ink prints slightly hotter than it appears on a calibrated monitor.

## Mockup and listing in one pass

I drop the PNG into a Placeit mockup, export three angles at 2000x2000, and write the listing copy with the agent persona in the first sentence. A title like “Research Agent Tee – Magnifying Glass Design” outranks “Cool AI Shirt” in search because it matches buyer intent.

## One honest trade-off

The workflow above optimizes for print fidelity, not speed. Skipping the vector text step and the second upscaling pass saves roughly thirty minutes per design but raises the reprint rate sharply; for a catalog with thin margins, that time is cheaper than replacement orders. If you are testing a single concept, the shortcut is fine. If you are building a library, do the full pass.
