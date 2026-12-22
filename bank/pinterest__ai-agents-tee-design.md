# AI agents tee design

# How I Use AI Agents to Design Print-Ready T-Shirts Without Touching a Design Tool

I've sold over 2,300 shirts through Printful and Redbubble since 2021. For the first two years, I designed every graphic myself in Photoshop—layers, masks, color separations, the works. Last year I handed the creative heavy lifting to a crew of AI agents. My design time dropped from 45 minutes per shirt to under 8 minutes. Here's the exact system.

## The Agent Stack I Actually Run

**Agent 1: Research Scout** (CrewAI + SerpAPI)  
Scrapes the top 50 best-selling designs in a niche on Merch by Amazon, Etsy, and Redbubble. Pulls titles, tags, price points, and review counts. Outputs a JSON file with 12 data points per listing.

**Agent 2: Concept Generator** (LangChain + GPT-4o + Midjourney v6)  
Takes the research JSON, identifies 3 underserved sub-niches, writes 15 detailed Midjourney prompts per sub-niche. Each prompt includes: style tokens (`--style raw --stylize 250`), aspect ratio (`--ar 45:54` for 4500×5400px), and negative prompts for text artifacts.

**Agent 3: Quality Gate** (Python + CLIP + custom heuristic)  
Downloads the 45 generated images, scores each on: text legibility (OCR confidence > 0.85), composition balance (rule-of-thirds deviation < 12%), color count (≤ 8 for DTG), and trademark risk (CLIP similarity to known IP < 0.3). Keeps top 3.

**Agent 4: Print Prep** (Stable Diffusion ControlNet + ImageMagick)  
Upscales to 4500×5400px at 300 DPI, removes background to transparent PNG, applies DTG-safe color profile (SWOP v2), adds 0.125" bleed, outputs print-ready file + mockup on a Bella+Canvas 3001 flat lay.

**Agent 5: Listing Writer** (GPT-4o + keyword CSV)  
Writes SEO title (≤ 140 chars), 13 tags (mix of broad/long-tail), and 150-word description with 2 bullet points. Pushes to Printful API via webhook.

All five agents run in a single CrewAI flow. Total wall-clock time: 6 minutes 40 seconds per batch of 3 designs.

## Concrete Numbers From My Last 30 Days

| Metric | Manual Era | Agent Era |
|--------|------------|-----------|
| Designs launched | 12 | 67 |
| Average daily revenue | $47 | $183 |
| Rejection rate (Printful) | 8% | 3% |
| Time invested/week | 9 hrs | 2.5 hrs |
| Midjourney cost | $30/mo | $30/mo |
| API/token cost | $0 | $18/mo |

The revenue jump isn't magic—it's volume. I'm testing 5× more niches. Most still fail. But the winners compound.

## The Exact Prompt Template Agent 2 Uses

```
A t-shirt graphic for [NICHE], [STYLE], [COLOR_PALETTE], vector-flat illustration, thick clean lines, isolated on white, no text, no watermark, no signature, symmetrical composition, commercial print quality --ar 45:54 --style raw --stylize 250 --v 6.0 --no text, letters, numbers, watermark, signature, gradient, photorealistic, 3d, shadow, background, mockup, model, fabric texture
```

Replace the three bracketed variables per sub-niche. Example that sold 47 units last month:

```
A t-shirt graphic for mushroom foraging, vintage field guide illustration, muted earth tones (olive, burnt umber, cream), vector-flat illustration, thick clean lines, isolated on white, no text, no watermark, no signature, symmetrical composition, commercial print quality --ar 45:54 --style raw --stylize 250 --v 6.0 --no text, letters, numbers, watermark, signature, gradient, photorealistic, 3d, shadow, background, mockup, model, fabric texture
```

## One Honest Limitation

The agents cannot reliably generate **text-based designs**—typography, slogans, hand-lettered quotes. Midjourney v6 still hallucinates glyphs. CLIP scoring catches 90% of them, but the 10% that slip through waste print proofs. I still hand-draw text designs in Illustrator. If your niche lives on phrases ("Mom Life," "Tactical Dad"), this system covers maybe 40% of your needs.

## What I'd Change If Starting Over

I'd build Agent 0: a trend spotter that watches Google Trends, TikTok hashtags, and Reddit thread velocity for emerging micro-niches, then feeds them to Agent 1 automatically. Right now I still pick the seed niches manually every Sunday. That's the last human bottleneck.

---

**Files you need to replicate this:**  
- `crew.py` (CrewAI flow definition)  
- `tools/research_scout.py` (SerpAPI wrapper)  
- `tools/quality_gate.py` (CLIP + heuristic scorer)  
- `tools/print_prep.py` (ControlNet upscale + ImageMagick pipeline)  
- `.env` with keys: `OPENAI_API_KEY`, `MIDJOURNEY_API_KEY`, `SERPAPI_KEY`, `PRINTFUL_API_KEY`

Total setup cost: ~$60/mo in API credits + $30 Midjourney + 2 evenings of Python wiring. Pays for itself after the 4th winning design.
