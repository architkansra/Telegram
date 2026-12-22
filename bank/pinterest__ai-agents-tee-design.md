# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I've designed over 200 tee concepts in the last two years. The first 50 were terrible — generic prompts, muddy compositions, text that looked like a ransom note. Then I built a repeatable workflow using AI agents that cut my concept-to-print-ready time from 3 hours to 45 minutes.

Here's the exact system.

## The Agent Stack I Actually Use

**Midjourney v6** for base imagery — still the best at textile-friendly compositions. I run it through Discord with a dedicated server so my prompt history stays organized.

**ChatGPT-4o** for prompt engineering and copy variations. I feed it my design brief and it returns 15 prompt variations with specific parameters: `--ar 3:4 --stylize 250 --v 6 --no text, watermark, signature, border, frame`.

**Adobe Illustrator** (not AI) for final vector cleanup. No agent handles halftone separation or trap registration reliably yet. I tried. Wasted 40 hours on "AI vectorizers" that produce 500-layer nightmares.

**Placeit** for mockups. Their API lets me batch-generate 12 colorways in 3 minutes flat.

## My 5-Step Workflow

### 1. Define the Niche Micro-Problem
Don't prompt "cool dog shirt." Prompt: "minimalist line art of a corgi stuck in a dog door, viewed from behind, single continuous line, negative space forms a bone shape, 2-color max, screen-print ready."

The constraint *is* the design. I keep a Notion database of 200+ micro-problems tagged by subculture: #vanlife, #dnd, #plantparent, #mechanic. Each gets 3-5 design attempts.

### 2. Generate 50 Variations, Kill 47
I run 10 prompt variations × 5 seeds each. Midjourney's `--chaos 35` helps. I upscale only the 3 that survive my checklist:
- Works at 12" × 16" without detail loss
- Max 3 colors (including shirt color)
- No gradients, no photorealism
- Text area reserved if slogan needed
- Composition centered for front-print

### 3. Vector Trace in Illustrator
Image Trace → 6 colors max → Expand → Select by color → Merge → Simplify path (98% precision). This takes 12 minutes per design. I save each as an `.ai` template with layers: `Art`, `Registration`, `Color_1`, `Color_2`, `Color_3`.

### 4. Color Separation & Trap
Manual. Always manual. I add 0.5pt stroke to lighter colors trapping into darker. Black gets 1pt overprint. White underbase for dark shirts. I learned this the hard way after a $340 misprint run.

### 5. Mockup Batch & Test
Placeit API → 12 shirt colors × 3 models × 2 angles = 72 images. I upload to a private Pinterest board, share with 5 buyers in my niche Discord, ask: "Which 3 would you buy at $28?" Only proceed if 3+ say yes.

## Numbers That Matter

| Metric | My Average |
|--------|------------|
| Concept to print-ready | 45 min |
| Designs tested per month | 40 |
| Designs approved for print | 8-12 |
| Sell-through rate (first 30 days) | 67% |
| Return rate | 2.3% |

## The Honest Trade-Off

**You lose serendipity.** This system kills happy accidents. My best-selling design ever — a raccoon wearing a headlamp reading "Trash Panda Security" — came from a failed prompt where `--chaos 80` glitched the raccoon's eyes into flashlights. The agent workflow would have discarded that glitch.

I now schedule one "chaos session" monthly: pure high-chaos prompting, no checklist, just hunting for weirdness. It's 10% of my time but produced 3 of my top 10 sellers.

## Starter Prompt Template

Copy this into ChatGPT with your niche:

> Generate 15 Midjourney v6 prompts for [NICHE] t-shirt designs. Constraints: 2-3 colors max, screen-print friendly, centered composition, 12x16 inches, no text, no gradients, bold simple shapes. Include `--ar 3:4 --stylize 250 --v 6 --no text watermark signature border frame photorealistic gradient` in each. Output as markdown code blocks.

Run the outputs. Kill ruthlessly. Vectorize manually. Test before you print.

---

*Want my Notion template with 200 micro-problems and the Illustrator action set? Drop a comment — I'll share the link if 10 people ask.*
