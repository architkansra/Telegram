# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I've designed over 200 t-shirts in the last two years. The first 50 took me weeks each. The last 50 took me about 45 minutes each. The difference wasn't skill — it was building a reliable AI agent workflow that handles the parts I used to grind through manually.

Here's the exact system I use.

## The Agent Stack I Actually Run

**Primary: Midjourney v6.1** for concept generation and final art  
**Secondary: DALL-E 3** for text-heavy designs where typography matters  
**Tertiary: Stable Diffusion XL (local)** for rapid iteration and style transfers  
**Cleanup: Photoshop + Vectorizer.ai** for production-ready files

I run these through a custom n8n workflow that chains them together. Total setup cost: about $40/month in API credits plus $20/month for Midjourney. Runs on a Mac Mini M2 — no cloud GPU needed.

## The 5-Step Workflow

### 1. Niche Research (15 minutes)

I don't guess. I pull 50 top-selling designs from Merch Informer for a specific sub-niche — say "vintage mushroom foraging humor" — and feed the titles, tags, and descriptions into a local LLM (Llama 3.1 70B via Ollama) with this prompt:

> "Analyze these 50 bestselling designs. Identify 5 recurring visual motifs, 3 color palettes, 4 composition patterns, and 2 underserved angles. Output as JSON."

The underserved angles are gold. Last month it surfaced "mycologist field notes aesthetic" — zero competition, high search volume.

### 2. Concept Generation (10 minutes)

I feed the JSON output into Midjourney via a structured prompt template:

```
/imagine prompt: [MOTIF] in [PALETTE] style, [COMPOSITION], [UNDERSERVED ANGLE], t-shirt design, isolated white background, vector style, clean lines, --ar 3:4 --stylize 250 --v 6.1
```

I run 4 variations per underserved angle (8 total). Takes about 3 minutes. I upscale the 3 strongest.

### 3. Typography Integration (12 minutes)

Midjourney still butchers text. I take the 3 upscaled images into DALL-E 3 with:

> "Add the text '[EXACT PHRASE]' in [FONT STYLE] at [PLACEMENT]. Keep the existing illustration exactly as-is. White background."

DALL-E 3 nails text placement about 70% of the time. For the other 30%, I move to step 4.

### 4. Manual Polish (8 minutes)

Photoshop actions handle the repetitive stuff:
- Action 1: Auto-select white background, refine edge, create transparency
- Action 2: Vectorize via Vectorizer.ai API (costs $0.05/image)
- Action 3: Color separation for screen print (max 6 colors)
- Action 4: Generate 5 mockups (front, back, folded, worn, flat lay)

Total hands-on time: 8 minutes per design.

### 5. Listing Automation (5 minutes)

Another n8n workflow pushes to Merch by Amazon, Redbubble, and Teepublic simultaneously:
- Title: [Niche Keyword] + [Design Descriptor] + [Target Audience]
- Bullets: 3 benefit-driven, 2 spec-driven
- Tags: 15 from Merch Informer + 5 long-tail from agent research

## Numbers That Matter

| Metric | Before Agents | After Agents |
|--------|---------------|--------------|
| Designs/month | 8 | 45 |
| Avg. time/design | 4.5 hours | 50 minutes |
| Monthly revenue | $340 | $2,180 |
| Rejection rate | 12% | 3% |

The rejection rate dropped because the vectorization action catches transparency halos and color count issues before upload.

## The Honest Limitation

**This workflow fails on highly specific licensed-adjacent concepts.** 

If the underserved angle is "retro NASA mission patches but for fictional mars colonies," the agents produce beautiful work. But if it's "exact replica of the Apollo 11 patch with one color changed," Midjourney and DALL-E both either hallucinate details or refuse. I still have to hand-draw those in Illustrator — about 2 hours per design. The agent pipeline handles maybe 85% of viable niches. The other 15% requires traditional skills.

## One Trick That Saved Me 200+ Hours

I built a **style reference library** in Midjourney: 50 reference images tagged by niche (cottagecore, dark academia, vintage travel poster, etc.). Instead of prompting styles from scratch, I use `--sref` with the relevant reference image code. Consistency jumped from "lucky" to "reliable." 

To build yours: generate 10 images in a style you like, save the job IDs, organize in a Notion database with niche tags. Takes 3 hours once. Pays off forever.

## File Structure I Use

```
/designs/
  /2024-11-15_mushroom-foraging/
    /01_raw/           # Midjourney outputs
    /02_text/          # DALL-E 3 attempts
    /03_final/         # Vectorized, color-separated PNGs
    /04_mockups/       # 5 mockups each
    /05_listings/      # CSV for each platform
    metadata.json      # niche, keywords, agent prompts used
```

The metadata.json lets me replicate winners. When a design hits 50+ sales, I trace back the exact prompt chain and reuse the pattern.

## Start Small

Don't build the full n8n workflow day one. Start with:
1. Midjourney + manual Photoshop cleanup
2. Add DALL-E 3 for text
3. Add Vectorizer.ai
4. *Then* automate the piping

I ran steps 1-3 manually for 60 designs before automating. You learn the failure modes that way — and you'll know exactly what the automation needs to handle.

The agents don't replace taste. They replace drudgery. You still need to pick the niche, judge the output, and know when the machine is hallucinating a sixth finger on a mushroom forager. That judgment is the skill that compounds.
