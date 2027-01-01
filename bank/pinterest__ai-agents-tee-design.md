# AI agents tee design

# How I Use AI Agents to Create Print-Ready T-Shirt Designs

I've generated over 3,000 t-shirt concepts using AI agents in the last eighteen months. About 200 of those made it to actual production on Printful and Printify. The gap between "looks cool on screen" and "prints clean on a Gildan 64000" is where most people waste time. Here's the workflow that actually works.

## My Agent Stack

**Primary generation:** Midjourney v6.1 (--style raw --stylize 250 --v 6.1) for illustrated concepts. DALL-E 3 via ChatGPT Plus for text-heavy designs where typography placement matters. Stable Diffusion XL 1.0 with ControlNet (canny + depth) for pose-specific character work.

**Upscaling:** Topaz Gigapixel AI 7.2 (standard model, 4x, face recovery off for non-portraits). I batch process 50 at a time overnight.

**Background removal:** Remove.bg API (paid tier, 500 credits/month). Handles semi-transparent edges on distressed textures better than the free tools.

**Vector conversion:** Vectorizer.ai for clean line work. Adobe Illustrator's Image Trace (High Fidelity Photo preset, 16 colors, noise 1px, paths 90%, corners 75%, ignore white checked) for complex gradients.

## The 6-Step Production Pipeline

### 1. Prompt Engineering for Print Constraints

I build prompts around the physical constraints first. A design for 12"×16" front print at 300 DPI needs 3600×4800 pixels minimum. Midjourney's default 1024×1024 won't cut it.

My base prompt structure:
```
t-shirt design, [subject], [style], isolated on pure white background #FFFFFF, vector-friendly clean edges, no gradients thinner than 2pt, no details smaller than 0.5mm at 12" width, --ar 3:4 --style raw --stylize 200 --v 6.1
```

The "no details smaller than 0.5mm" clause saves hours of cleanup. At 300 DPI, 0.5mm = 6 pixels. Anything finer disappears or turns to mud on fabric.

### 2. Aspect Ratio Discipline

I generate at 3:4 (portrait) for standard front prints, 1:1 for pocket prints, 16:9 for oversized back prints. Never crop later—cropping kills resolution. If the composition needs adjusting, I re-roll with `--ar` changed and `--seed` locked.

### 3. Color Separation Preview

Before upscaling, I run every candidate through a quick Photoshop action: Image → Mode → Indexed Color → 8 colors → Custom palette with my printer's exact ink set (Printful's 8-color DTG: CMYK + RG + White + Black). If the design collapses to posterized garbage at 8 colors, I discard it. This kills 60% of candidates instantly.

### 4. Upscale → Clean → Vector

Topaz Gigapixel 4x → Remove.bg → Vectorizer.ai → Illustrator cleanup. The Illustrator step is non-negotiable. Auto-trace leaves 200-500 stray anchor points per design. I run a custom action: Select All → Object → Path → Simplify (Curve Precision 98%, Angle Threshold 120°) → Delete unused swatches → Expand Appearance. Typical file drops from 45MB to 3.2MB SVG.

### 5. Print File Specs

Final export per printer requirements:

| Platform | Format | Color Space | DPI | Dimensions | Background |
|----------|--------|-------------|-----|------------|------------|
| Printful DTG | PNG | sRGB IEC61966-2.1 | 300 | 3600×4800px | Transparent |
| Printify DTG | PNG | sRGB | 300 | 3600×4800px | Transparent |
| Screen print prep | AI | Pantone Solid Coated | N/A | Vector | Separated layers |

I maintain a master `.ai` file with each color on its own layer, named `INK_Cyan`, `INK_Magenta`, etc. Screen printers love this. DTG printers ignore it but it costs me nothing.

### 6. Physical Proof Before Scale

I order one sample per 10 designs. Cost: ~$18/shirt including shipping. I check: registration on dark garments (white underbase bleed), gradient banding on midtones, fine line survival at collar seam. About 15% fail this gate. Those get revised or retired.

## The Honest Limitation

**AI agents cannot reliably handle text placement for final production.** Midjourney v6.1 spells "COFFEE" as "COFEE" or "COFFEEEE" 40% of the time. DALL-E 3 does better but centers text unpredictably. My workaround: generate illustration-only concepts, then add typography in Illustrator using licensed fonts (I use Fontspring's web license, $12/month for 50 fonts). This adds 8-12 minutes per design but eliminates the #1 rejection reason from print partners.

## One Practical Habit

Every Sunday I batch-generate 200 concepts (4 hours), filter to 30 viable (1 hour), process the pipeline (3 hours), and queue samples for Monday shipping. Monday morning I have physical proofs. By Friday I know which 3-5 designs earn a listing. The rest archive to a dated folder—never delete, storage is cheap.

The system isn't magic. It's a constraint-first pipeline that respects the physics of ink on cotton. Respect the constraints, and the agents become reliable production tools instead of slot machines.
