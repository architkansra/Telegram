# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I've designed over 200 t-shirts in the last two years. The first 50 took me weeks each. The last 50 took me about 45 minutes apiece. The difference wasn't talent—it was building a repeatable AI agent workflow that handles the parts I used to grind through manually.

Here's the exact system I use, including where it still falls short.

## The Agent Stack I Actually Run

**Primary: Midjourney v6** for concept generation. I run it through Discord with a dedicated server and three channels: `rough-concepts`, `refined`, `production-ready`. 

**Secondary: DALL-E 3** via ChatGPT Plus for text-heavy designs where typography matters. Midjourney still hallucinates letters; DALL-E 3 gets spelling right about 80% of the time.

**Vectorizer: Vectorizer.ai** (paid tier, $9.99/month). I tried the free alternatives—Autotracer, SVGator, even Inkscape's trace bitmap. They all leave jagged edges on halftone gradients. Vectorizer.ai handles 300 DPI exports cleanly.

**Mockup: Placeit** for lifestyle shots, **Printful's mockup generator** for flat lays. I stopped photographing physical samples after order #200.

## My 4-Stage Prompt Pipeline

### Stage 1: Concept Flood (50 generations)
```
/imagine prompt: vintage screen print style, [niche topic], limited color palette --stylize 250 --chaos 35 --ar 3:4 --v 6
```
I keep `--chaos` high (30-40) and `--stylize` moderate (200-300). This gives me wild variation without losing coherence. I generate 50, save 8-12 to `rough-concepts`.

### Stage 2: Style Lock (20 generations)
Take the best 3 from Stage 1. Use their seed values with `--style raw` and lower chaos:
```
/imagine prompt: [winning prompt] --seed 123456789 --style raw --chaos 10 --stylize 150 --ar 3:4 --v 6
```
This narrows the aesthetic while keeping the core composition. I'll get 20 variations, pick 4-5 for `refined`.

### Stage 3: Production Prep (10 generations)
Add technical constraints:
```
/imagine prompt: [refined prompt], isolated on white, vector flat design, no gradients, max 6 colors, screen print ready --no shading, gradients, photorealistic, texture --ar 3:4 --v 6
```
The `--no` parameter is critical. Without it, Midjourney sneaks in drop shadows and subtle gradients that murder screen printing separations.

### Stage 4: Text Integration (DALL-E 3)
For designs needing slogans, I switch to ChatGPT:
> "Create a t-shirt design featuring [concept from Stage 3]. Text: '[exact phrase]'. Style: vintage screen print, distressed texture, [color palette]. Text must be perfectly legible, centered, arched top/bottom as specified. White background."

I'll run this 5-8 times. DALL-E 3 nails spelling maybe 4 out of 5 attempts.

## Color Separation Reality Check

Here's where the workflow breaks: **AI doesn't understand spot colors.**

Midjourney gives you RGB. Screen printers need Pantone separations. My process:

1. Vectorizer.ai → SVG
2. Open in Illustrator (I use CS6, perpetual license)
3. `Image Trace` → `High Fidelity Photo` → `Expand`
4. Select each color group → `Edit > Edit Colors > Recolor Artwork`
5. Map to my standard palette: **PMS 7541 C (navy), PMS 7621 C (red), PMS 7499 C (olive), PMS 7530 C (cream), PMS 426 C (charcoal), White**

This takes 15-20 minutes per design. I've tried automating it with scripts—the color clustering never matches what a separator expects. I still do it manually.

## File Delivery Specs My Printers Accept

| Spec | Requirement |
|------|-------------|
| Format | AI (CS6 compatible) + high-res PNG (300 DPI, transparent) |
| Dimensions | 12" × 16" max print area |
| Color mode | Spot colors only, no CMYK, no RGB |
| Halftones | 45 LPI, 22.5° angle, ellipse dot |
| Minimum line weight | 1.5 pt |
| Knockouts | 0.5 pt trap between colors |

I learned the hard way that 1 pt lines disappear on discharge prints. 1.5 pt is my floor.

## The Honest Limitation

**AI agents cannot design for specific garment construction.**

They don't know:
- How a design stretches across a size 2XL vs. XS
- Where collar ribbing interrupts a chest print
- How discharge ink reacts to 100% cotton vs. tri-blend
- Seam placement on raglan vs. set-in sleeves

I've had three designs print beautifully on samples, then fail on production runs because the art crossed a side seam on larger sizes. The AI has zero concept of garment engineering. I now keep a `garment-constraints.md` file with template overlays for each blank I use (Gildan 18000, Bella+Canvas 3001, Next Level 3600). I manually check every design against these before sending to print.

## My Weekly Output Numbers

- **Concept generation:** 2 hours (Monday)
- **Refinement & vectorizing:** 3 hours (Tuesday)
- **Color separation & file prep:** 4 hours (Wednesday)
- **Mockups & listing creation:** 2 hours (Thursday)
- **Buffer/QA:** 2 hours (Friday)

**Total: ~13 hours for 12-15 production-ready designs.**

Before this system: 40+ hours for the same output.

## One Trick That Saved Me 6 Hours Monthly

Create a **prompt library** in Notion (or Obsidian, whatever). Tag every successful prompt with:
- Niche (e.g., `mushroom-foraging`, `vintage-motorcycle`)
- Style (`distressed-screen-print`, `minimal-line-art`, `retro-typography`)
- Color count (`3-color`, `6-color`)
- Blank compatibility (`gildan-18000-safe`, `bella-canvas-3001-safe`)

When a niche sells, I don't start from scratch. I pull the tagged prompts, swap
