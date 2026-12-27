# AI agents tee design

# Designing T-Shirts With AI Agents: My Repeatable Workflow

I run a small print-on-demand shop, and about a year ago I stopped designing shirts one at a time and started handing the grunt work to AI agents. The shift doubled my output without doubling my hours. Here is the exact workflow I use, including the parts that still go wrong.

## The Stack I Actually Use

Nothing fancy. I keep it to four tools:

- **Claude** for brief generation and prompt refinement
- **Midjourney v6** for image generation
- **Photopea** (free, browser-based) for cleanup and sizing
- **Printify** for mockups and fulfillment

I tried DALL-E for a while, but Midjourney handles typography and texture better for apparel. That said, DALL-E is fine if you only do flat graphic tees.

## Step 1: Brief the Agent, Not the Image

This is the biggest mistake people make. They type "cool cat shirt" into an image generator and wonder why it looks generic.

Instead I write a structured brief first. My template:

```
Niche: [specific audience, e.g. "retired mechanics"]
Vibe: [2-3 adjectives]
Color palette: [3 hex codes]
Avoid: [things that print badly - thin lines, gradients]
Format: [DTG, sublimation, embroidery mockup]
```

I paste that brief into Claude and ask it to generate 10 distinct prompt variations. Each variation targets a different angle within the niche. From those 10, I usually keep 3.

## Step 2: Generate With Discipline

I run the 3 kept prompts through Midjourney with `--ar 4:5` for standard tees and `--ar 1:1` for pocket prints. I always add `--no text` to the first pass because AI text on shirts is still unreliable, then handle typography separately in Photopea.

Each batch of 3 prompts costs me roughly 6-8 generation credits and 20 minutes of waiting and culling.

## Step 3: The Cleanup That Matters

Raw AI output is never print-ready. My cleanup checklist:

1. Upscale to at least 4500x5400px at 300 DPI (DTG standard)
2. Remove the background in Photopea using Select Subject
3. Flatten colors - I limit to 8 colors max for cost reasons
4. Add a 1px stroke in the shirt color to prevent haloing
5. Test on a black mockup AND a white mockup

That fifth step has saved me from at least a dozen failed listings. A design that pops on white can disappear on black.

## Step 4: Typography Layer

I keep a folder of 15 licensed fonts. I never let the AI render text directly into the design. Instead I generate the graphic element, then overlay text in Photopea. This alone cut my rejection rate from Printify's quality checks in half.

## The Honest Trade-Off

Here is what I will not sugarcoat: AI agents get you to 80% fast, but the last 20% - the cleanup, the color flattening, the typography - still requires a human eye. If you skip that, you will get returns, bad reviews, and platform takedowns for copyright-adjacent designs. I have seen shops get their entire Printify account suspended because they uploaded raw AI output with a recognizable copyrighted character buried in the noise.

The speed is real. The quality ceiling is also real. Budget 15 minutes of human finishing per design and you will be fine.

## Numbers From My Last 30 Days

- Designs created: 42
- Listed: 38
- Sold at least once: 11
- Refunds: 2 (both sizing issues, not design)
- Time per finished design: ~25 minutes

That conversion rate is not glamorous, but it is consistent, and consistency is what keeps a POD shop alive.
