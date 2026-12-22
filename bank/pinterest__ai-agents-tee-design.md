# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I've designed over 200 shirts for my print-on-demand stores. The first 150 took me weeks each. The last 50 took me about three hours total. The difference wasn't better prompts—it was building a small team of AI agents that each handle one piece of the pipeline.

Here's the exact system I use.

## The Agent Roster

I run four specialized agents through a local orchestration script (Python, ~200 lines). Each agent has a single job and a strict output format.

**Agent 1: Trend Scout**  
Pulls from Etsy's sold listings via the public API, filters for shirts with 50+ sales in the last 90 days, extracts the design keywords, color palettes, and text phrases. Outputs a JSON array of 20 concepts with proven demand signals.

**Agent 2: Concept Refiner**  
Takes the raw concepts and rewrites them into Midjourney prompts optimized for t-shirt composition: isolated on white, vector-friendly, 4500x5400px, specific style tokens (retro sunset, distressed typography, minimal line art). It also generates three variant prompts per concept—one safe, one weird, one crossover.

**Agent 3: Asset Generator**  
Calls Midjourney via the Discord API (unofficial wrapper), downloads the 4x upscales, runs them through a background removal model (RMBG-1.4), then auto-traces to SVG with Potrace. Outputs print-ready PNG + SVG pairs in a dated folder structure.

**Agent 4: Listing Builder**  
Feeds the design metadata into a Jinja2 template that writes titles, bullets, and 13 tags optimized for Etsy's search algorithm. Also generates the mockup images using Placeit's API (shirt color variants: black, navy, heather gray, white).

## The Orchestration Script

```python
# run_pipeline.py
from agents import scout, refine, generate, list_builder

concepts = scout.fetch_top_concepts(limit=20)
prompts = refine.build_prompts(concepts)
assets = generate.run_batch(prompts, output_dir="drops/$(date +%Y%m%d)")
listings = list_builder.create_listings(assets)
listings.push_to_etsy(draft=True)
```

I run this once a week. It produces 60 draft listings. I review them in 20 minutes, kill the duds, publish the rest.

## Numbers That Matter

- **Cost per design**: ~$0.18 (Midjourney GPU minutes + API calls)
- **Time per batch**: 3 hours wall-clock, 12 minutes active
- **Publish rate**: 65% of drafts go live
- **Conversion**: 2.3% visitor-to-order on published designs (store average: 1.8%)

## The Honest Trade-Off

The system produces volume, not breakthroughs. My best-selling shirt of all time—a hand-drawn illustration of a tired coder hugging a server rack—came from me sitting down with Procreate for six hours. The agents have never produced a design that hits the top 1% of revenue. They reliably fill the 60-80th percentile.

If you need a catalog fast, this works. If you need a hero design, you still have to make it yourself.

## What You Need to Replicate This

1. **Midjourney subscription** ($30/mo for unlimited relax mode)
2. **Etsy API access** (apply for developer keys)
3. **Placeit API** ($29/mo for mockup generation)
4. **Python 3.10+** with `requests`, `jinja2`, `potrace`, `rembg`
5. **A VPS or local machine** that can run the Discord bot connection 24/7

Total monthly overhead: ~$75. Pays for itself after 4-5 shirts.

## One Maintenance Note

Midjourney's prompt syntax shifts every few months. I spend about 45 minutes each quarter updating Agent 2's prompt templates when versions roll over. Set a calendar reminder or your output quality degrades silently.

---

*Want the full orchestration script and prompt templates? I've packaged them as a GitHub repo with setup instructions. Link in the pin description.*
