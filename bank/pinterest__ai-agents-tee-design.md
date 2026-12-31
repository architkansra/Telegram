# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I've designed over 200 t-shirts using AI agents in the last two years. About 40 of them generate consistent monthly revenue. The rest sit in my archive teaching me what doesn't work. Here's the exact system I use.

## The Agent Stack That Works

I don't use a single AI tool. I chain three specialized agents together:

**Agent 1: Concept Researcher** (Claude with browsing)
- Input: niche + target audience + price point
- Output: 15-20 design concepts with search volume estimates
- Time: 8-12 minutes per niche

**Agent 2: Prompt Engineer** (GPT-4 with my custom instructions)
- Input: winning concept + technical specs (300 DPI, 4500x5400px, transparent background)
- Output: 5 optimized Midjourney prompts per concept
- Includes: style modifiers, negative prompts, aspect ratio flags

**Agent 3: Quality Controller** (local Python script + CLIP interrogator)
- Input: generated images
- Output: pass/fail on resolution, text legibility, trademark risk, print suitability
- Rejects ~60% of generations automatically

## My Actual Workflow (Numbers Included)

**Monday: Research Sprint**
- Run Agent 1 on 3 niches (example: "retro camping," "vintage mushroom foraging," "mechanical keyboard enthusiasts")
- Cost: ~$2.40 in API calls
- Keep 2-3 concepts per niche with >500 monthly searches and <50 competing designs on Merch/Amazon

**Tuesday: Generation Marathon**
- Feed winning concepts to Agent 2
- Batch generate 150-200 images in Midjourney (--v 6.0, --stylize 250, --quality 2)
- Cost: ~$15 in GPU time
- Let Agent 3 filter overnight

**Wednesday: Manual Review**
- Typically 40-60 images pass automated checks
- I personally review each for: text placement (safe zone: 3.5" from edges), color count (max 6 for screen print), niche authenticity
- Final selection: 12-18 designs

**Thursday: Listing & Testing**
- Upload to Merch by Amazon + Redbubble + TeePublic
- Title formula: `[Niche Keyword] + [Style] + [Target Audience] + T-Shirt`
- Example: "Vintage Mushroom Foraging Guide Illustration Mycology Lover Tee"
- Run 5-day auto-bid campaigns at $3/day per design

## The Honest Limitation

**Agent 3 cannot detect cultural nuance.** It passed a "vintage camping" design that used a Native American-inspired pattern I didn't recognize. Got flagged and removed within 48 hours. Lost $40 in ad spend. Now I manually cross-reference every passing design against a cultural sensitivity checklist before upload. No agent catches this reliably.

## Tools & Costs (Current Pricing)

| Tool | Monthly Cost | Purpose |
|------|-------------|---------|
| Claude Pro | $20 | Agent 1 research |
| GPT-4 API | ~$15 | Agent 2 prompting |
| Midjourney | $30 | Generation |
| Python/CLIP (local) | $0 | Agent 3 filtering |
| Merch/Redbubble/TeePublic | $0 | Distribution |
| **Total** | **~$65** | **Per design batch** |

## One Metric I Track Religiously

**Designs per profitable niche.** My threshold: 3+ designs selling in the same niche before I double down. Single winners are flukes. Niche depth = sustainable income.

## What I'd Tell My Past Self

Stop generating "cool art." Start generating **searchable solutions**. The mushroom foraging design sells because people search "mycology gift for boyfriend." The abstract fungal art I loved? Zero sales. The agent doesn't know your customer. You do. Feed it that knowledge.
