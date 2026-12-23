# AI agents tee design

# How I Design T-Shirts With AI Agents: A Repeatable Workflow

I've sold over 2,300 shirts across Printful and Printify using AI-generated designs. The workflow below is what I actually run—no theory, just the steps that move files from prompt to published listing.

---

## The Stack I Use

| Tool | Purpose | Cost |
|------|---------|------|
| Midjourney v6 | Base artwork generation | $30/mo |
| Adobe Illustrator | Vector cleanup, text layout | $22.99/mo |
| Remove.bg API | Background stripping | $0.20/image |
| Placeit | Mockups for listings | $14.95/mo |
| ChatGPT Plus | Prompt refinement, SEO copy | $20/mo |

Total monthly overhead: ~$88. I recover that on roughly 12 shirt sales.

---

## Phase 1: Prompt Engineering That Doesn't Waste Credits

I used to burn 200+ generations per design. Now I average 8–12. The difference is a prompt template I refined over six months:

```
/imagine prompt: [SUBJECT] in [STYLE], [COLOR PALETTE], [COMPOSITION], [TECHNICAL SPECS] --ar 3:4 --stylize 250 --v 6 --no text, watermark, signature, border, frame, mockup, model, hands, fingers
```

**Real example that produced a top-10 seller:**

```
/imagine prompt: vintage botanical illustration of monstera deliciosa leaves, muted sage and terracotta palette, centered symmetrical composition, clean linework with subtle stippling texture, high contrast for screen printing --ar 3:4 --stylize 250 --v 6 --no text, watermark, signature, border, frame, mockup, model, hands, fingers
```

**Key parameters I lock in:**
- `--ar 3:4` — matches standard tee print area (12" × 16")
- `--stylize 250` — enough artistic interpretation without losing recognizability
- `--no` list — eliminates the artifacts that cost hours in cleanup

---

## Phase 2: From Raster to Print-Ready Vector

Midjourney outputs 1024×1024 or 1792×1024. That's not print resolution. Here's the pipeline:

1. **Upscale in Midjourney** — hit "Upscale (Subtle)" twice. Gets me to ~3072×3072.
2. **Remove.bg API call** — strips background via CLI: `remove-bg -i input.png -o output.png --alpha-matting`
3. **Illustrator Image Trace** — Settings: Mode: Black and White, Threshold: 128, Paths: 90%, Corners: 90%, Noise: 1px. Expand. Ungroup. Delete white shapes.
4. **Manual cleanup** — This is where the 45 minutes goes. Delete stray anchor points. Simplify paths (Object → Path → Simplify, 98% curve precision). Merge overlapping shapes with Pathfinder.
5. **Color separation** — Each print color gets its own layer. I limit to 4 colors max (including shirt color). More colors = higher DTG cost and alignment risk.

**Hard constraint:** Final vector must be under 5,000 anchor points per color layer. Printful rejects anything heavier.

---

## Phase 3: Typography That Doesn't Look Like AI

AI text is garbage. I never use Midjourney for words. Instead:

1. **Font pairing system** — One display, one body. My go-to pairs:
   - Display: *Bebas Neue* / *Anton* / *Permanent Marker*
   - Body: *Inter* / *DM Sans* / *IBM Plex Sans*
2. **Hierarchy rule** — Display at 72–96pt, body at 18–24pt, all caps for display only.
3. **Placement** — Text stays 0.5" from design edge minimum. Centered unless the art demands asymmetry.
4. **Knockout vs. overprint** — Light text on dark art = knockout (white underbase). Dark text on light art = direct print. I test both in Illustrator's Separations Preview.

---

## Phase 4: Mockups That Convert

I stopped using generic flat lays. My conversion rate jumped 34% when I switched to:

- **Lifestyle shots** — Placeit's "urban street" and "coffee shop" environments
- **Video mockups** — 8-second loops for Instagram Reels/TikTok cross-post
- **Size reference** — Always include a photo with a ruler or common object (coffee mug, phone)

**File naming convention for Pinterest SEO:**
```
monstera-botanical-tee-sage-terracotta-unisex-organic-cotton-mockup-01.jpg
monstera-botanical-tee-sage-terracotta-unisex-organic-cotton-lifestyle-01.jpg
monstera-botanical-tee-sage-terracotta-unisex-organic-cotton-detail-01.jpg
```

---

## Phase 5: Listing Optimization

**Title formula:** `[Primary Keyword] [Style] [Audience] [Material] [Fit]`
Example: `Vintage Botanical Monstera T-Shirt Unisex Organic Cotton Relaxed Fit`

**Tags (13 max on Etsy, 15 on Redbubble):**
1. Primary keyword
2. Style descriptor
3. Niche audience
4. Occasion
5. Color palette
6. Print method
7. Fabric type
8. Fit type
9. Sleeve length
10. Neckline
11. Seasonal (evergreen only: "year-round")
12. Gift recipient
13. Brandable phrase

**Description structure:**
- Hook (1 sentence, benefit-focused)
- Specs table (fabric weight, print method, sizing link)
- Care instructions
- Shipping timeline
- One personal note about the design origin

---

## The Honest Limitation

**AI agents cannot reliably handle trademark-adjacent concepts.** I've had three designs flagged for "IP similarity" despite zero direct references—Midjourney's training data includes enough protected IP that latent space proximity triggers takedowns. My workaround: run every final design through Google Lens reverse image search before publishing. It adds 3 minutes per design and has caught 7 near-misses in the last quarter.

---

## Numbers That Matter

| Metric | My Average |
|--------|------------|
| Generations per approved design | 9.4 |
| Vector cleanup time | 42 minutes |
| Listing creation time | 18 minutes |
| Designs published per week | 6–8 |
| Sell
