# AI agents tee design

# How I Use AI Agents to Create Print-Ready T-Shirt Designs (And Where the Workflow Still Breaks)

I've generated over 2,000 t-shirt concepts using AI agents in the past eighteen months. About 340 made it to actual production. Here's the pipeline that gets me from prompt to print file without wasting money on bad samples.

## The Agent Stack I Actually Use

**Primary generation:** Midjourney v6.1 (Discord) for illustrated/conceptual work, DALL-E 3 (ChatGPT Plus) for typography-heavy designs, Stable Diffusion XL (local, Automatic1111) when I need full control over inpainting and ControlNet.

**Vector conversion:** Vectorizer.ai (paid tier) for raster-to-SVG, then manual cleanup in Illustrator. I've tested every auto-tracer—Vectorizer.ai handles halftone gradients and distressed textures with the fewest artifacts.

**Color separation:** Separation Studio NXT (trial, then $29/mo) for simulated process and spot color work. It's the only tool that reliably gives me clean underbase plates for dark garments without manual trapping.

**Mockup validation:** Placeit for quick client previews, but final proofing happens on a $40 heat press with Pellon 931B test squares before any bulk order.

## My 6-Step Prompt-to-Production Workflow

### 1. Define the Print Constraints First

Before I open any AI tool, I write the spec sheet:

- **Print method:** DTG (direct-to-garment), screen print, DTF (direct-to-film), or sublimation
- **Max colors:** 6 for screen, unlimited for DTG/DTF, but I cap at 8 to keep costs down
- **Print area:** 12" × 16" max for adult unisex, 10" × 12" for youth
- **Fabric:** 100% cotton, tri-blend, polyester—each changes ink behavior
- **Underbase requirement:** Yes/no, and choke/trap values (0.5pt choke, 1pt trap standard)

This sheet lives in a Notion template. I duplicate it for every project. No exceptions.

### 2. Prompt for the Print Method, Not Just the Aesthetic

**Screen print prompt structure:**
> `t-shirt design, [subject], vector style, flat colors, clean edges, max 6 colors, no gradients, no photographic detail, isolated on white, 300 dpi --ar 3:4 --stylize 250 --v 6.1`

**DTG/DTF prompt structure:**
> `t-shirt design, [subject], high detail, full color, transparent background, 300 dpi, print ready --ar 3:4 --stylize 400 --v 6.1`

The `--stylize` parameter matters. Lower (100-300) for screen print—cleaner shapes, fewer micro-details that choke screens. Higher (400-750) for DTG where the printer handles fine detail.

I generate 24-36 variations per concept. Midjourney's `--repeat` parameter saves hours: `--repeat 12` gives me a batch while I work on vector cleanup for the previous batch.

### 3. Upscale and Clean in One Pass

Midjourney's native upscaler (--upscale 2) gets me to ~2048px. For production I need 4500px minimum on the long edge at 300 dpi.

**My upscale chain:**
1. Midjourney 2x upscale → download
2. Topaz Gigapixel AI (standard model, 4x, suppress artifacts: 15, recover detail: 35) → 8192px
3. Vectorizer.ai → SVG
4. Illustrator: delete stray points, simplify paths (Curve Precision 98%, Angle Threshold 12°), expand appearance, merge overlapping shapes

This takes 3-4 minutes per design once the batch is queued. The Gigapixel step is non-negotiable—Vectorizer.ai on native Midjourney output produces jagged curves on curves under 2mm radius.

### 4. Color Reduction for Screen Print

For screen jobs, I run the SVG through a custom Illustrator action:

1. Select all → Recolor Artwork → Limit to 6 colors (or spec max)
2. Manual merge: any two colors within ΔE 3.0 get combined
3. Create spot color swatches (Pantone Solid Coated) named `INK_01`, `INK_02`...
4. Generate separation preview: View → Separations Preview → check each plate for islands under 0.5pt

**Honest limitation:** The auto-recolor misses semantic color relationships. A design with "army green" and "olive" as separate colors will keep both even though they're visually identical on fabric. I catch this manually every time. No agent solves this reliably yet.

### 5. Underbase and Trap Setup

In Separation Studio:
- Load the spot-color SVG
- Auto-generate underbase (choke 0.5pt)
- Auto-trap all colors to underbase (spread 1pt)
- Manual review: any knockouts where fabric shows through get 0.25pt additional spread
- Export: one PDF per screen + composite proof

For DTG/DTF: skip Separation Studio. Export print-ready PNG at 300 dpi, 4500px long edge, sRGB IEC61966-2.1, transparent background. Most DTG RIPs handle the rest.

### 6. Physical Proof Before Bulk

I press one test on the actual garment blank (same SKU, same color) using:
- Heat press: 330°F, 15 seconds, medium pressure (DTG/DTF)
- Screen: flash cure 220°F, final cure 320°F per ink spec

I check: registration, color accuracy against Pantone swatch book, hand feel, stretch test (pull 20% horizontal, no cracking), wash test (one cycle cold, tumble low).

Only after the physical proof passes do I send the order to the print partner.

## Numbers That Matter

| Metric | My Average | Notes |
|--------|------------|-------|
| Prompt-to-vector time | 18 min | Includes Gigapixel queue |
| Screen-ready separations | 45 min/design | Manual trap review is the bottleneck |
| DTG-ready PNG | 8 min/design | No separation step |
| First-pass print success | 87% | Screen print. DTG
