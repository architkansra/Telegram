# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I've been selling print-on-demand shirts for three years. The first two were mostly manual — I'd sketch concepts in Procreate, hire freelancers on Fiverr for $15-30 per design, wait 3-5 days, then iterate. My catalog grew to maybe 40 designs. Last year I started experimenting with AI agents instead of single prompts. The difference isn't magic. It's workflow.

## What an Agent Actually Does vs. a Prompt

A prompt gives you one image. An agent runs a loop: generate → evaluate → refine → generate again. I use a local setup with ComfyUI and a custom node pack that handles the iteration. The agent takes a design brief, produces 12 variations, scores them against criteria I set (contrast, text readability at 300 DPI, color count under 8 for screen printing), then feeds the top 3 back in with specific revision notes.

My typical run: 4 minutes, 36 generations, 3 final files ready for upload.

## My Concrete Stack

**Hardware:** RTX 4070 12GB, 32GB RAM. Local inference only — no API costs after setup.

**Software:** ComfyUI with these custom nodes:
- `ComfyUI-Impact-Pack` for masking and regional editing
- `ComfyUI-LayerStyle` for non-destructive text effects
- `was-node-suite-comfyui` for batch processing
- `comfyui-controlnet-aux` for pose/edge guidance

**Models:** 
- Base: `juggernautXL_v9` for photorealistic elements
- LoRA: `tee-design-v2` (trained on 2,000 vintage shirt scans, 15 epochs)
- Upscaler: `4x-UltraSharp` for final 4500×5400 output

**Agent logic:** A Python script that wraps the ComfyUI API. It reads a JSON brief, runs the graph, evaluates with CLIP aesthetic score + custom heuristics (text legibility via OCR, color palette analysis), writes revision notes, loops.

## A Real Design Brief I Used Last Month

```json
{
  "concept": "retro camping badge",
  "style": "1970s national park patch",
  "text": "MOUNTAINS CALLING\nEST. 1973",
  "colors": ["#2D5016", "#8FBC8F", "#F5F5DC", "#1A1A1A"],
  "constraints": {
    "max_colors": 6,
    "min_text_height_px": 180,
    "no_gradients": true,
    "transparent_background": true
  },
  "iterations": 3,
  "variations_per_iteration": 12
}
```

The agent produced 36 total images. I kept 3. One sells 8-12 units/week at $21.99 on a Gildan 18000 blank.

## The Part Nobody Talks About: Prep Work

The agent is only as good as the assets you feed it. I maintain a local library of 340 vetted vector elements — pine trees, mountain silhouettes, banner ribbons, distressed textures — all SVG, organized by tag. The agent pulls from this library via ControlNet reference images instead of hallucinating shapes from scratch.

Building that library took 40 hours over two weekends. It saves me roughly 2 hours per design now.

## One Honest Limitation

**Typography still fails 40% of the time.** The agent can place text on a curve, apply distress, match vintage kerning — but it hallucinates ligatures, drops ascenders on 'h' and 'k', or spaces "MOUNTAINS" as "MOUN TAINS" on iteration 3 after nailing it on iteration 1.

My fix: I generate text separately in Affinity Designer (2 minutes), export as transparent PNG, feed it to the agent as a ControlNet reference with `strength: 0.85`. The agent then builds the illustration *around* locked text. Adds a step. Worth it.

## Upload Pipeline

Final files go through a tiny QA script:
1. `magick identify -format "%w %h %[colorspace]"` — confirms 4500×5400, sRGB
2. `python check_transparency.py` — verifies no stray white pixels
3. `python palette_count.py` — confirms ≤8 colors for screen print compatibility
4. Rename: `SKU-{niche}-{style}-{colorway}.png`
5. Bulk upload via Merch Informer CSV template (15 designs at once)

## Numbers That Matter

| Metric | Manual (Old) | Agent (Now) |
|--------|--------------|-------------|
| Designs/week | 3-4 | 12-15 |
| Cost/design | $15-30 | $0.08 (electricity) |
| Revisions/design | 2-3 rounds | 0-1 (built into agent) |
| Time to live listing | 4-6 days | 45 minutes |
| Monthly revenue | $1,200 | $4,800 |

The revenue jump isn't just volume — it's that I can test 5 niches simultaneously instead of betting on one. Three niches flopped. Two stuck. That's the real advantage.

## If You're Starting Today

Don't buy a course. Install ComfyUI. Run the `tee-design-v2` LoRA on 50 test generations. Study which prompts produce clean edges at 300 DPI. Build your vector library. Write your first agent script in 100 lines of Python. The stack is free. The learning curve is real. The compounding starts at week 3.
