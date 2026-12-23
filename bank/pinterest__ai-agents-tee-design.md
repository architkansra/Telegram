# AI agents tee design

# Designing T-Shirts With AI Agents: My Repeatable Workflow

I run a small print-on-demand shop, and about a third of my catalog now comes from designs I produce with AI agents rather than from scratch in Illustrator. Not because agents are magic, but because they handle the repetitive parts I used to do by hand: generating variation sets, checking dimensions, and naming files consistently. Here is the workflow I actually use, with the numbers and tools that matter.

## The setup I use

- **Agent framework:** I use a lightweight task agent that can chain calls to an image model and a file-naming script. Anything that can run sequential prompts with tool access works.
- **Image model:** A model that accepts detailed prompts and outputs at least 300 DPI at print size. I target 4500 x 5400 px for standard apparel.
- **Canvas:** 15 x 18 inches at 300 DPI, sRGB, transparent background where the design allows it.
- **Templates:** Three base mockup PSDs (front, back, sleeve) with smart objects so I can drop art in and export previews without resizing.

## Step-by-step process

**1. Brief the agent with constraints, not vibes.** I give it a short spec: subject, style keywords, color palette limited to 4 hex codes, and the exact canvas dimensions. Vague prompts like "make a cool mountain tee" produce mush. A spec like "line-art pine forest, 3 colors max, #1F3B2F #E8DCC4 #C97B3A, centered composition, 60% canvas coverage" gives usable output.

**2. Generate in batches of 6.** One image at a time wastes time because the agent re-reads context each run. Six at a time lets me compare variations and pick 2-3 keepers. I discard the rest without editing them.

**3. Vectorize or upscale before anything else.** Raster AI art at 1024 px looks fine on screen and prints terribly. I upscale to 4500 x 5400 px with a dedicated upscaler, then run a vector trace for designs that need crisp edges (logos, text, geometric shapes). Soft painterly designs stay raster but must be at full resolution.

**4. Run the agent's QA pass.** I have the agent check three things: resolution meets 300 DPI at the target dimensions, no stray pixels outside the design area, and the background is fully transparent (alpha channel check). This catches about 70% of the errors I used to miss.

**5. Export naming convention.** Files get named `designname_colorway_size_px.png`. The agent handles this, and it matters more than it sounds. When you have 40 designs, "final2.png" is how files get lost.

**6. Mockup and list.** Drop into the PSD templates, export 3 preview images per design, write the listing copy. I do listing copy myself because agents tend to stuff keywords and it reads badly.

## What actually saves time

The agent does not make me faster at designing. It makes me faster at **producing variants**. The creative judgment, picking the good ones, still takes me about the same 10 minutes per design. What dropped from 45 minutes to about 12 minutes is the mechanical work: resizing, format conversion, transparency cleanup, and file naming.

## The honest limitation

AI agents are weak at **typography and precise placement**. If your design needs exact kerning, specific brand colors matched to Pantone, or text that reads cleanly at small sizes, plan to finish those by hand in a proper editor. I treat agent output as a starting asset, not a finished file. For text-heavy or brand-strict designs, I still build from scratch.

## A quick checklist before you print

- Resolution 4500 x 5400 px minimum at 300 DPI
- Transparent background verified (not white that looks transparent)
- No stray artifacts outside the design bounds
- Color count within your printer's limit (mine caps at 8 for DTG)
- File name matches your catalog system
- Mockup preview checked on both light and dark garment colors

If you try this, start with one product type and one style. Expanding too fast is how I ended up with 30 designs and no consistent look. Consistency sells better than variety.
