# AI agents tee design

# Designing T-Shirt Graphics for AI Agent Brands Using a Multi-Step AI Workflow

I spent three weeks last quarter building a merchandise line for a small AI agent startup, and the process taught me more about production constraints than about art. The final run was 200 units across four designs, and getting there required a workflow that combined prompt engineering, manual cleanup, and garment-specific color decisions. Here is exactly how I did it.

## The Core Problem

AI image generators produce stunning images that fail on shirts. The failure modes are predictable: too much detail that muddies at print size, gradients that band on fabric, and text that looks like text but is not actually legible. A design that works at 1024x1024 on a monitor often looks like a smudge at 14 inches wide on cotton.

## My Workflow

I use a five-step pipeline. Each step has a specific tool and a specific failure mode I watch for.

### Step 1: Concept Sketching with a Text Model

Before touching an image generator, I write a structured prompt document. For each design I define:

- Subject (one noun phrase)
- Style reference (two adjectives plus one artist or era)
- Color palette (three hex codes maximum)
- Negative space intent (where the shirt color shows through)

Example for a "recursive agent" design: subject is a looped arrow forming an infinity symbol, style is "minimalist line art, 1970s corporate logo," palette is #1a1a1a, #f5f5f0, #c8a951, negative space is the shirt color forming the background.

This document takes ten minutes per design and saves hours of regenerating.

### Step 2: Generation with Midjourney v6

I generate at 1024x1024 with the --style raw flag and --no text, watermark, gradient, photorealistic. I request eight variations per concept and pick one or two. The --no gradient flag is critical because fabric printing struggles with smooth transitions.

A useful trick: append "isolated on solid white background, vector-friendly" to the prompt. This forces the model toward flat color regions and cleaner edges.

### Step 3: Vectorization in Vectorizer.ai

Midjourney outputs raster. Shirts need vector for clean scaling. I upload to Vectorizer.ai, which produces SVG files with reasonable color reduction. I set the color count to four maximum, matching my three hex codes plus one accent.

The output is never perfect. I import the SVG into Illustrator and spend fifteen to thirty minutes per design removing stray anchor points and closing gaps where the vectorizer invented hairline cracks.

### Step 4: Color Separation for Screen Printing

If printing screen (which I do for runs above fifty units), each color needs its own film. I use Illustrator's Recolor Artwork panel to map every color to a Pantone value. For the recursive agent design I settled on Pantone Black C, Pantone Warm Gray 1 C, and Pantone 1245 C for the gold accent.

The honest limitation here: Pantone books cost money and digital previews lie. I order a single strike-off (test print on actual fabric) before approving the full run. That strike-off costs $45 and takes four days. Skipping it has cost me a full reprint once.

### Step 5: Mockup and Approval

I place the final vector on a flat-lay shirt template in Photoshop using the Multiply blend mode on the design layer so the fabric texture shows through. I export at 2000px wide for client review.

## What I Got Wrong the First Time

My first design used seven colors and a halftone gradient. The printer quoted $18 per unit for a 200-unit run. After reducing to three flat colors, the same run cost $7.40 per unit. The difference between a profitable merchandise line and a money pit was mostly about color count discipline.

## Pricing Reality

For a 200-unit run at three colors on a standard Gildan tee, expect roughly $7-9 per unit including setup fees. Retail pricing lands between $28-34 for this market. That leaves $19-27 gross margin per unit before shipping and handling costs, which I have found sufficient to cover a small monthly ad budget.

## One Honest Trade-off

AI-generated shirt designs look original but they are not truly original in a copyright sense. Midjourney's terms grant commercial usage rights, but the underlying model was trained on copyrighted work. I include a short disclosure in my store FAQ stating that designs were created with AI assistance. Two customers have asked about it. Neither asked for a refund. Whether that disclosure is sufficient is a question I cannot answer definitively, and I would not advise anyone to treat AI outputs as fully cleared intellectual property.
