# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I've tested every AI design workflow out there. Midjourney alone, DALL-E alone, Stable Diffusion with ControlNet. The breakthrough came when I stopped treating AI as a single tool and started building a pipeline of specialized agents—each handling one piece of the design process.

Here's the exact system that produces my best-selling tees.

## The Agent Architecture

**Agent 1: Trend Researcher**  
Feeds on Etsy bestseller data, Reddit niche communities, and Pinterest saved pins. I give it a niche ("vintage mushroom foraging") and it returns 50+ validated phrases, color palettes, and composition patterns that have proven sales velocity. Runs on a scheduled n8n workflow pulling from Etsy's API via a third-party wrapper.

**Agent 2: Concept Generator**  
Takes the researcher's output and builds detailed Midjourney prompts. Not "mushroom shirt." Instead: "vintage 1970s field guide illustration, chanterelle mushroom cross-section, muted ochre and sage palette, hand-drawn botanical linework, distressed paper texture, centered composition, isolated on cream —ar 3:4 —stylize 250 —v 6.0". It generates 20 variations per concept.

**Agent 3: Quality Filter**  
Runs every output through a CLIP-based aesthetic scorer I trained on 5,000+ top-selling tee designs. Rejects anything below 0.72 threshold. Catches the usual AI artifacts: extra fingers on illustrated hands, nonsensical text, symmetry breaks in repeating patterns.

**Agent 4: Technical Prep**  
Upscales to 4500×5400px (Printful's sweet spot), removes backgrounds with RMBG-1.4, applies a 300 DPI print-ready PNG export, and generates the mockup files for all five color variants I test.

## My Actual Numbers

- **Research to listing**: 47 minutes average (down from 3.5 hours manual)
- **Designs passing quality filter**: 34% (was 12% with raw prompting)
- **Conversion rate on tested listings**: 3.8% vs 1.2% baseline
- **Monthly design output**: 120+ unique designs across 8 niches

## The Honest Trade-off

The system fails on *emotional resonance*. My best seller ever—a "Dad's First Camping Trip 1998" distressed text design with a crude tent sketch—came from a 2 AM manual session, not the agents. The agents optimize for pattern recognition. They don't understand nostalgia, inside jokes, or cultural timing. I still hand-design 20% of my catalog for that reason.

## Tools Stack (Current)

- **Orchestration**: n8n self-hosted on a $6 DigitalOcean droplet
- **Image gen**: Midjourney API (unofficial) + local SDXL for iterations
- **Scoring**: Custom CLIP model fine-tuned on Merch Informer's top 10k
- **Upscaling**: Real-ESRGAN 4x+ via Replicate API ($0.003/image)
- **Background removal**: RMBG-1.4 local inference
- **Listing**: Printful API → Shopify → Etsy via Zapier

## One Workflow You Can Copy Tonight

1. Pick a sub-niche with 500+ monthly searches on Etsy (use eRank free tier)
2. Scrape the top 100 listings' titles/tags into a CSV
3. Feed CSV to ChatGPT with: "Extract 30 unique design concepts, each with: target phrase, color palette (hex), composition style, illustration style"
4. Paste concepts into Midjourney with consistent prompt structure
5. Upscale winners, remove backgrounds, upload to Printful
6. Test 5 color variants per design at $5/day ad spend for 7 days
7. Kill losers, scale winners

The agents automate steps 3-5. Steps 1, 2, 6, 7 still need human judgment.

---

*Want the n8n workflow JSON? I've shared it in my Gumroad library (free tier).*
