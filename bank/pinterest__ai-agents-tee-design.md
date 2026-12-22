# AI agents tee design

# How I Use AI Agents to Create Print-Ready T-Shirt Designs

I've generated over 2,000 t-shirt designs using AI agents since late 2022. Most failed quality checks. The ones that passed share a specific pipeline I refined through trial and error. Here's the exact workflow that consistently produces files my print provider accepts on the first upload.

## My Tool Stack

**Primary generation:** Midjourney v6 (--style raw --stylize 250 --v 6) for illustrated concepts, DALL-E 3 via ChatGPT for typography-heavy designs where text accuracy matters more than artistic flair.

**Background removal:** Remove.bg API (batch processing, 500 images/month on their $0.20/credit plan) — faster and cleaner than Photoshop's Select Subject for the halftone/grunge textures common in tee art.

**Vector conversion:** Vectorizer.ai for line art and text designs ($9.99/month unlimited). For complex illustrations, I manually trace in Illustrator using Image Trace: 16 colors, Noise 1px, Paths 90%, Corners 10%.

**Upscaling:** Topaz Gigapixel AI (standard model, 4x, suppress noise 20, remove blur 15) — beats Midjourney's native upscaler for preserving fine linework at 4500px width.

## The 6-Step Pipeline

### 1. Prompt Structure That Prints Clean

Every prompt follows this template:

```
[subject] + [style modifiers] + [technical constraints] + [negative constraints]
```

Example that works:
```
vintage sunset mountain landscape, retro 1970s travel poster style, limited palette 4 colors max, thick bold outlines, isolated on pure white background --no gradients, shadows, photorealism, fine details, text, watermarks, border --ar 3:4 --style raw --stylize 200
```

Key constraints I never skip: `isolated on pure white background`, `limited palette [N] colors max`, `thick bold outlines`. These three cut my rejection rate from 40% to under 8%.

### 2. Aspect Ratio & Resolution Targets

I generate at `--ar 3:4` (portrait) or `--ar 1:1` (square) because:
- 3:4 scales cleanly to 12"×16" standard tee print area
- 1:1 works for chest logos and pocket prints

Target final pixel dimensions: **4500×6000px (3:4)** or **4500×4500px (1:1)** at 300 DPI. Midjourney's native 1024px output needs 4.4x upscale — hence Gigapixel.

### 3. Color Separation for Screen Printing

For designs going to screen print (not DTG), I enforce max 6 colors in the prompt. After vectorizing, I run this Illustrator checklist:

1. Select All → Object → Expand Appearance
2. Window → Image Trace → Expand
3. Select each color group → Merge in Pathfinder
4. Count unique fills — if >6, simplify with Recolor Artwork → Limit to 6 colors
5. Save as AI + export PNG with transparent background at 300 DPI

### 4. Typography Handling

AI agents still hallucinate letterforms. My rule: **never trust AI text for final output.**

Workflow:
- Generate illustration-only in Midjourney (`--no text, letters, words, typography`)
- Add text in Illustrator using licensed fonts (MyFonts/Creative Market, $15-40 per family)
- Kern manually — AI spacing is never production-ready
- Convert to outlines before export

### 5. Halftone & Texture Prep

Vintage/grunge styles sell best but murder DTG printers if not prepped. My method:

1. In Photoshop: Filter → Filter Gallery → Sketch → Halftone Pattern (Size 2, Contrast 5, Pattern Type: Dot)
2. Set layer to Multiply, Opacity 15-25%
3. Add Layer Mask → paint black over solid areas that should stay opaque (faces, logos, text)
4. Flatten → Save PNG

This keeps the "worn" look without flooding white ink on dark garments.

### 6. Final QA Checklist (Every Single File)

Before uploading to Printful/Printify/Gelato:

- [ ] 300 DPI confirmed in Photoshop Image Size dialog
- [ ] Dimensions match print provider spec exactly (no 4499×5998 — must be 4500×6000)
- [ ] Transparent background verified: place over #000000 and #FFFFFF layers, check for halos
- [ ] Color mode: RGB for DTG, CMYK converted for screen print (Edit → Convert to Profile → US Web Coated SWOP v2)
- [ ] File size < 100MB (provider limit) — if over, re-export PNG with compression 6

## The Honest Limitation

**AI agents cannot reliably handle trademark-adjacent IP.** I learned this after 47 designs got flagged across three POD platforms. "Vintage band tee aesthetic" prompts inevitably produce recognizable logos, album art fragments, or likenesses. The agents don't "know" IP law — they reproduce statistical patterns from training data that includes protected work.

My workaround: I maintain a private reference library of 200+ public domain and CC0 assets (NASA archives, vintage travel posters, botanical illustrations pre-1928). I feed these as `--cref` (character reference) and `--sref` (style reference) images in Midjourney v6. This keeps the vintage aesthetic while staying legally defensible. It adds ~15 minutes per design but eliminates takedowns.

---

**One practical tip:** Batch your QA. I process 50 designs at once — run all through Remove.bg API, then all through Gigapixel, then all through the Photoshop checklist. Context switching between tools kills throughput. My
