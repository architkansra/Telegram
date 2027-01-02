# AI agents tee design

# How I Use AI Agents to Design Custom Tees (and Where They Still Fall Short)

I've been running t-shirt designs through AI agents for about two years across print-on-demand stores, and the workflow has matured into something that actually produces sellable designs — not just novelty experiments. Here's exactly how I do it.

## The Core Tool Stack

I don't rely on a single AI. The pipeline uses four tools in sequence:

- **Claude** for concept ideation and prompt engineering (the design briefs)
- **Midjourney v6** for generating the actual artwork from those briefs
- **remove.bg API** for clean background removal (takes under 3 seconds per image)
- **Printful's mockup generator** for placing finished art on garment templates

Each step feeds the next. No shortcuts.

## The Prompt Structure That Works

Most people fail with AI tee design because they type something like "cool vintage shirt design." That produces garbage. Here's the prompt template I use:

```
[Subject] in [style], [color palette], [composition type], 
suitable for screen printing, white background, 
[reference artists or eras], bold lines, high contrast, 
no gradients, no photorealism
```

A real example I used last quarter:

```
Skeleton riding a bicycle in woodcut engraving style, 
black and single-color red palette, centered composition, 
suitable for screen printing, white background, 
inspired by 1970s underground comix, bold lines, high contrast, 
no gradients, no photorealism
```

The constraints matter. "No gradients" and "suitable for screen printing" are doing heavy lifting — they force the AI toward designs that actually print cleanly on fabric instead of producing something that looks fine on screen but turns to mud at 300 DPI on cotton.

## My 6-Step Production Process

**Step 1: Generate 20 concepts per niche.** I pick a niche (I rotate through pet owners, outdoor hobbies, and occupation-specific humor), then feed Claude 5 seed ideas and ask it to expand each into 4 unique prompt variations using the template above.

**Step 2: Batch-generate in Midjourney.** I run all 20 prompts and pull the 3–5 that have clean silhouettes and readable detail. I'm looking for designs where I could squint and still recognize the shape.

**Step 3: Upscale and clean.** I upscale selections to 4500×5400 pixels (my standard for a 12×10.8 inch print area), then run them through remove.bg. I manually check edges — AI sometimes leaves stray pixels around thin lines or text.

**Step 4: Add text separately.** I never trust AI to generate readable typography on tees. I pull the cleaned artwork into Canva Pro and add lettering myself using either Brutal Type or Inked Out from their library. Typography is where most AI tee sellers fail — the generated text looks almost right but has weird kerning or misspellings.

**Step 5: Print test.** I order a single sample through Printful before listing anything. I'm checking for color fidelity (AI generates in RGB, screens print in CMYK-ish), line weight survival, and whether the design reads at actual wear distance (arm's length).

**Step 6: Mockup and list.** I generate 3 mockup styles — flat lay, model-wearing, and lifestyle context — then list on Etsy with tags pulled from eRank.

## The Numbers

Out of roughly 200 designs I've pushed through this pipeline:

- About 60 pass my quality bar after generation (30% survival rate)
- Roughly 40 become actual listings after editing and text addition
- About 12–15 per month get organic sales
- My bestseller (a geometric mountain deer design) has moved 340+ units across two platforms

My average production cost per listed design is about $1.80 (Midjourney subscription divided across generations plus remove.bg credits). Printful handles fulfillment at roughly $12–14 per shirt depending on the blank.

## The Honest Limitation

AI agents are exceptional at producing volume and variety. They are terrible at cultural specificity.

I've watched the AI generate designs that look technically impressive but completely miss the inside-joke humor or community-specific references that actually drive t-shirt sales. A design about "nurses" might look great but feel generic. A human designer who knows nursing culture would make something that makes actual nurses laugh and want to wear it.

My workaround: I use AI for the visual execution and base compositions, but I handle niche research and concept direction myself. I spend time in subreddits, Facebook groups, and Etsy bestseller lists for my target audience. The AI draws. I decide what's worth drawing.

## File Format Rules I Never Break

- PNG with transparent background, 300 DPI minimum
- Maximum file size: 12 MB (Printful's ceiling)
- No design elements closer than 0.5 inches to the print area edge
- Single-color designs outperform complex multi-color ones for profit margins on DTG printing

Keep these constant and you won't lose sales to rejected uploads or terrible print quality.

## Where This Is Heading

I'm experimenting with having Claude write the prompts, Midjourney generate, and then running a vision model to auto-score the output for printability (line clarity, contrast ratio, edge cleanliness). It's early — the auto-scoring catches maybe 70% of bad outputs — but it's cutting my manual review time significantly.

The tools change. The pipeline structure doesn't. Generate broadly, filter hard, add human judgment at the edges, and test before you scale.
