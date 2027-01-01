# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I've made 247 t-shirt designs in the last eighteen months using AI agents. Nineteen of them generate consistent monthly revenue. The other 228 taught me what doesn't work.

Here's the exact workflow I use now.

## The Stack That Works

**Primary design agent:** Midjourney v6 (Discord) — $30/month for unlimited generations  
**Refinement agent:** Adobe Firefly (web) — included with Creative Cloud  
**Vector conversion:** Vectorizer.ai — $9.99/month  
**Mockup generation:** Placeit — $14.95/month  
**Listing automation:** Merch Informer — $19.99/month  

Total monthly tool cost: ~$75. My best month netted $3,400. My worst month: $47.

## My 6-Step Process

### 1. Niche Research (30 minutes)

I don't guess. I pull data.

Open Merch Informer, filter by:
- Monthly sales > 50
- Competition score < 60
- Price point $19.99–$24.99

Export the top 50 keywords. Recent winners for me: "retro camping," "vintage mushroom foraging," "analog photography humor." Notice the pattern? Specific subcultures. Not "funny shirts."

### 2. Prompt Engineering (15 minutes per design)

I use a template system. Base prompt structure:

```
[style] illustration of [subject], [specific details], [color palette], [technical specs], --ar 3:4 --stylize 250 --v 6
```

Real example that sold 230+ units:

```
vintage 1970s forest service patch design of a chanterelle mushroom with gills visible, pine needles, "PACIFIC NORTHWEST FORAGING CLUB" curved text, burnt orange and sage green on cream, screen print texture, halftone dots, --ar 3:4 --stylize 200 --v 6
```

Key parameters I've dialed in:
- `--stylize 150-300` (lower = more literal, higher = more artistic)
- `--ar 3:4` (perfect for Amazon Merch, Redbubble, Teepublic)
- `--no text, watermark, signature, border, frame` (critical)

### 3. Batch Generation (45 minutes)

I generate 40-60 variations per niche. Not 4-5. Forty.

Midjourney's `/imagine` accepts multiple prompts via permutation syntax:

```
/imagine prompt: vintage 1970s forest service patch design of a {chanterelle|morel|porcini|lobster} mushroom with gills visible, pine needles, "PACIFIC NORTHWEST FORAGING CLUB" curved text, {burnt orange and sage green|mustard and forest green|rust and olive} on cream, screen print texture, halftone dots, --ar 3:4 --stylize 200 --v 6
```

That single command produces 12 variations. I run 4-5 permutation batches per niche.

### 4. Curation & Refinement (60 minutes)

Brutal honesty: 85% of generations go straight to trash.

Keep criteria:
- Clean negative space (no weird artifacts in corners)
- Text readable at 2-inch width
- Maximum 4 colors (screen print reality)
- Works on dark AND light shirts

For the keepers, I use Firefly's generative fill to fix:
- Weird fingers on illustrated characters
- Incomplete halftone patterns
- Text kerning issues

Firefly prompt: "clean up halftone dots, make uniform, preserve vintage texture"

### 5. Vector Conversion & Prep (20 minutes per design)

Upload to Vectorizer.ai. Settings:
- Color mode: RGB
- Simplify: 2 (preserves texture detail)
- Corner threshold: 60
- Noise reduction: 15

Download SVG. Open in Illustrator. Non-negotiable checklist:
- [ ] Convert all text to outlines
- [ ] Merge overlapping shapes (Pathfinder > Unite)
- [ ] Delete stray points (Object > Path > Clean Up)
- [ ] Create 3 colorways: dark shirt, light shirt, heather
- [ ] Save as PNG 4500x5400px (300 DPI), transparent background

### 6. Listing & Testing (30 minutes)

Upload to Merch by Amazon, Redbubble, Teepublic simultaneously via their bulk tools.

Title formula: `[Niche Keyword] + [Style] + [Target Audience] + T-Shirt`

Example: "Vintage Mushroom Foraging Club 1970s Patch Design Mycology Lover T-Shirt"

Tags: 15 max. Mix broad + specific. "mushroom, foraging, mycology, vintage patch, 70s aesthetic, nature lover, hiking, pacific northwest, fungi, morel hunting"

First 72 hours: I run $5/day Amazon PPC auto-campaign. If CTR > 1.5% and ACOS < 35%, I scale to $15/day. If not, I kill it and move on.

## The Limitation Nobody Talks About

**AI agents cannot do market research.** They generate infinite variations of what you ask for. They don't know what buyers actually search for, what's trademarked, or what's saturated.

I learned this after 40 "cute cat astronaut" designs sold zero units. The niche was dead before I started.

The agent is a production tool. The strategy — niche selection, keyword research, trend anticipation — remains entirely human. I spend 60% of my time on research, 40% on production. Most beginners invert that ratio and wonder why they don't sell.

## Numbers That Matter

| Metric | My Average |
|--------|------------|
| Designs per niche tested | 12 |
| Niches tested per month | 8-10 |
| Designs that pass curation | 15-20% |
| Listings that sell within 30 days | 22% |
| Designs earning >$50/mo | 8% |
| Time per profitable design | ~3.5 hours |

## One Final Rule

If I wouldn't wear it myself, I don't list it. That filter alone eliminated 200+ designs that would have diluted my portfolio and wasted listing slots.

The designs I'm proud of? Those are the ones that sell.
