# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I started using AI agents for T-shirt design about a year into running my print-on-demand shop, after hitting the wall with manual Illustrator work. The first agent-generated design I listed sold 14 units in its first month. Not because it was better art than my hand-drawn work — but because I could test 40 concepts in the time I used to spend on 3. Here's the workflow I've settled into, including where it still breaks down.

## The Stack I Actually Use

Three tools, nothing exotic:

- **Midjourney v6** for base image generation. I run it in Discord, not through the web app, because the `--style raw` and `--ar` flags are faster to type than click.
- **ChatGPT with GPT-4o** as the "art director" agent. It writes prompts, critiques outputs, and generates the text overlays.
- **Canva Pro** for final layout, typography, and export to print-ready PNGs.

Total cost: about $45/month. I tried building everything in one tool and kept hitting walls — Midjourney can't do clean text, ChatGPT can't do reliable image generation at print resolution, and Canva can't generate from scratch. Splitting the labor across agents is the whole point.

## The Workflow: From Concept to Listing

### 1. Concept Batching (15 minutes)

I ask ChatGPT to generate 20 T-shirt concepts based on a niche. My prompt is specific:

> "Generate 20 T-shirt design concepts for [niche]. Each concept needs: a short punchy phrase (max 6 words), a visual element, and a color palette of 2-3 colors. Avoid overused clichés. Include at least 5 concepts that play on contrast or contradiction."

I get back 20 concepts. I pick 8. That's the filter — most are mediocre, a few are genuinely surprising. The contrast/concept constraint is what forces ideas beyond "mountain silhouette + inspirational quote."

### 2. Prompt Engineering for Print (30 minutes)

For each selected concept, I have ChatGPT write a Midjourney prompt. This is where most people fail — they describe a T-shirt design instead of a *transferrable graphic*. My prompt template:

```
[subject description], [style], isolated on pure white background, no background elements, clean edges, bold graphic, suitable for apparel printing, high contrast, vector-like, --ar 4:5 --style raw --v 6.0 --no background, scenery, gradients
```

The `--no` flags matter. Without them, Midjourney keeps adding atmospheric backgrounds that make the design unusable on fabric. I learned this after ruining 30 prints with muddy backgrounds that looked fine on screen.

I batch all 8 prompts in one Midjourney session. Generation takes about 4 minutes. I use the "U" upscale on the 2 strongest variations per concept, giving me 16 images to choose from.

### 3. Critique Loop (10 minutes)

Here's where the agent earns its keep. I screenshot each selected image and paste it into ChatGPT with:

> "Act as a print-on-demand art director. Critique this T-shirt design for: (1) readability at 10 feet, (2) printability on dark fabric, (3) visual interest without text. Rate 1-5 and suggest one fix."

ChatGPT is surprisingly good at catching scale problems — text too small, compositions too busy, colors that will muddy on black shirts. It's less good at taste. I override its opinions about 30% of the time, usually when it wants me to simplify something that's intentionally detailed.

### 4. Text Overlay in Canva (20 minutes for 8 designs)

ChatGPT generates the typography suggestions with font pairings. I use Canva's text effects — specifically "Outline" with 2px stroke on dark backgrounds. Export at 4500x5400px (15x18 inches at 300 DPI), PNG with transparent background.

### 5. Mockup and Listing (25 minutes)

Canva's mockup generator, or Placeit if I want lifestyle shots. I list on Etsy and my Shopify store simultaneously. Each design gets 3 mockup variations: on black tee, on white tee, and on a model.

## The Numbers

From my last 90 days of using this workflow:

- **8 designs per batch** (down from 3 when doing manually)
- **Average time per design: 12 minutes** (down from 45+)
- **Listing-to-first-sale: 4-9 days** on Etsy, slower on Shopify
- **Best performer: 31 units** in one month on a "bitter coffee club" design
- **Worst performer: 0 units**, a design I loved that nobody else did

The 0-sale design is worth talking about. It had a complex illustration that I thought was beautiful. The agent critique said it was "too detailed for apparel." I overrode it. I was wrong. The design is still listed and still hasn't sold. That's the lesson: the agent's taste isn't perfect, but its functional feedback (readability, scale) is usually right.

## Where This Workflow Still Breaks

**Typography is the gap.** AI agents can suggest fonts and layouts, but they can't reliably generate clean, print-ready text. I still hand-place every word in Canva. If someone solves this, I'll cut my workflow in half.

**Niche research is human work.** The agent generates concepts based on what I tell it. It doesn't know that "plant dad" is saturated but "plant widow" (someone who kills houseplants) still has room. I do trend research manually on Etsy and Pinterest before briefing the agent.

**Color accuracy.** What looks good on screen doesn't always translate to fabric. I've learned to desaturate everything by 15% before export — colors that are vibrant on monitor look neon (bad neon) on printed shirts.

## One Honest Limitation

The biggest trade-off: **volume creates sameness.** When you can generate 40 concepts in an afternoon, the temptation is to list all 40. I did this early on and my shop looked like a generic AI design mill. Sales dropped because there was no coherent brand identity.
