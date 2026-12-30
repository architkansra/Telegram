# AI agents tee design

# How I Use AI Agents to Create Print-Ready T-Shirt Designs That Actually Sell

I've generated over 2,000 t-shirt designs using AI agents in the last eighteen months. About 340 of them have made at least one sale. The rest sit in my archive—some because the niche was too crowded, some because the design quality wasn't there, and some because I never got around to listing them.

Here's the exact workflow that produces the keepers.

## The Agent Stack I Actually Use

**Primary generation:** Midjourney v6 (Discord) for concept exploration, then Stable Diffusion XL (local, Automatic1111) for controlled iterations. I don't use DALL-E 3 for apparel—it struggles with text placement and vector-friendly edges.

**Upscaling:** Topaz Gigapixel AI (paid) for final 2× upscale. It preserves line work better than the built-in Midjourney upscalers, especially on distressed textures.

**Background removal:** Adobe Express (free tier) for batch processing. It handles semi-transparent edges on distressed designs better than remove.bg.

**Vector conversion:** Vectorizer.ai (paid) for designs that need to scale to 18×24 inches without quality loss. I only vectorize about 15% of designs—most print-on-demand providers accept 4500×5400 px PNGs at 300 DPI.

**Color separation for screen print prep:** Separation Studio (trial version, then paid when a design hits 50+ sales). Most POD is DTG, but a few of my better sellers moved to screen print runs.

## The Prompt Template That Works

I don't write fresh prompts every time. I use a structured template with variables:

```
[style] [subject] [composition] [color palette] [technical specs] --ar 3:4 --stylize [250-750] --v 6.0
```

**Real example that produced a design selling 12 units/month:**

```
vintage screen print aesthetic, retro camping scene with pine trees and tent, centered composition with negative space for text placement, limited palette: forest green, cream, burnt orange, dark brown --ar 3:4 --stylize 400 --v 6.0
```

Key variables I adjust:
- **--stylize 250-400** for clean, vector-friendly line work
- **--stylize 500-750** for artistic, textured, "hand-drawn" feel
- **--ar 3:4** matches standard t-shirt print area (most POD platforms)
- **Negative space callout** in prompt saves hours of manual editing later

## The 7-Step Production Pipeline

### 1. Batch Generation (30 minutes)
Run 20-30 variations of a concept in Midjourney. Use `--repeat 4` with slight prompt variations. I target 4-6 usable concepts per batch.

### 2. Culling (10 minutes)
Delete anything with:
- Extra fingers, mutated anatomy
- Text artifacts (Midjourney still hallucinates fake words)
- Composition that won't center on a chest print
- Color counts above 6 (DTG handles more, but screen print costs scale with color count)

### 3. Upscale & Clean (20 minutes per design)
Topaz Gigapixel 2× → Adobe Express background removal → manual cleanup in Photoshop (clone stamp for stray artifacts, levels adjustment for pure white background).

### 4. Text Integration (15 minutes per design)
I add text *after* AI generation. Midjourney v6 handles short words okay, but kerning is unreliable. I use:
- **Font:** Bebas Neue (free) for bold headlines, Montserrat for body
- **Placement:** 1.5 inches below collar seam, centered horizontally
- **Stroke:** 2-3 px white stroke on dark designs, 2 px black on light designs—ensures readability on any shirt color

### 5. Color Profile & Specs (5 minutes)
Convert to sRGB IEC61966-2.1. Export 4500×5400 px PNG at 300 DPI, transparent background. File size typically 12-18 MB.

### 6. Mockup Generation (10 minutes)
Placeit (subscription) for lifestyle mockups. I generate 5 angles per design: front, back, detail, flat lay, model wearing. This is where most people skip effort—and it shows in click-through rates.

### 7. Listing & Tagging (15 minutes)
Title format: `[Primary Keyword] [Style] [Niche] T-Shirt | [Secondary Keyword]`
Tags: 13 tags max (Merch by Amazon limit). I pull from MerchantWords data—target keywords with 500-5000 monthly searches, competition under 5000 results.

## Numbers That Matter

| Metric | My Average | Threshold to Keep Design Active |
|--------|------------|--------------------------------|
| Designs per niche tested | 12 | — |
| Designs listed per niche | 4-6 | — |
| Days to first sale (winners) | 3-14 | >60 days = archive |
| Monthly revenue per winning design | $18-85 | <$5/mo after 90 days = archive |
| Time per finished listing | 55 min | — |
| Designs archived monthly | ~60% | — |

## The Honest Limitation

**AI agents cannot reliably produce cohesive design *systems*.** 

If you need a collection where 12 designs share a consistent line weight, color palette, and illustration style—say, for a brand launch—you'll spend more time forcing consistency through img2img and ControlNet than you would hiring an illustrator for 20 hours. I've tried. The "style drift" across generations is real, and ControlNet reference images only go so far.

For one-off designs in proven niches? Unbeatable speed-to-market. For building a recognizable brand visual language? Still needs human hands.

## What I'd Tell My Past Self

Start with one niche. Generate 50 designs. List 20. Expect 2-3 to sell. Reinforce *those* styles with 20 more variations. Archive the rest. Don't chase trends—chase search volume with manageable competition. And never, ever skip the mockup step. A mediocre design with great mockups outperforms a great design with lazy mockups every time.
