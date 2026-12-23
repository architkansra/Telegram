# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I've made 247 t-shirt designs in the last eighteen months. The first 180 were manual—me in Illustrator at 2 AM, moving vectors by two pixels. The last 67 came from an AI agent workflow I built. Revenue per design jumped from $12 to $47 average. Here's the exact system.

## The Agent Architecture

I run three specialized agents in sequence, each with a distinct role and prompt template. They communicate through a shared JSON context file.

**Agent 1: Concept Generator**
- Input: niche keyword + target audience + price tier
- Output: 15 design concepts with rationale
- Model: GPT-4o with temperature 0.8
- Cost per run: ~$0.18

**Agent 2: Prompt Engineer**
- Input: winning concept from Agent 1
- Output: 4 optimized Midjourney prompts (v6, --style raw, --stylize 250)
- Includes: aspect ratio, color palette hex codes, negative prompts
- Cost per run: ~$0.04

**Agent 3: Quality Gate**
- Input: generated images (upscaled to 4500x5400)
- Output: pass/fail + specific fix instructions
- Checks: text legibility at 12" width, color count under 8, transparent background integrity
- Cost per run: ~$0.06

Total compute cost per viable design: $0.28. I reject 60% at the Quality Gate. That's the trade-off—higher upfront rejection rate, but the ones that pass need zero human touch-up.

## The Prompt Templates That Work

**Agent 1 system prompt (abridged):**
```
You are a merch strategist. Given [niche], [audience], [price_tier], generate 15 concepts.
Each concept: title, one-sentence hook, visual description, estimated search volume (use Merch Informer API), competition score 1-10.
Prioritize: evergreen niches, emotional triggers, giftability.
Output valid JSON only.
```

**Agent 2 example output:**
```
{
  "prompts": [
    "vintage retro sunset mountain landscape, distressed texture, muted teal burnt orange cream palette, --ar 4:5 --style raw --stylize 250 --v 6 --no text watermark signature blur",
    "minimalist line art camping scene, single continuous line, forest green on cream, --ar 4:5 --style raw --stylize 200 --v 6 --no text watermark signature blur"
  ]
}
```

I store these in a Notion database tagged by niche. After 67 designs, I have 234 proven prompt variations.

## The Production Pipeline

**Monday:** Batch 20 niches through Agent 1. Takes 45 minutes. I review concepts over coffee, pick 8-10.

**Tuesday:** Run Agent 2 on selected concepts. Generate 4 prompts each = 32-40 Midjourney jobs. I run these in batches of 8 using the `/imagine` command with `--repeat 4`. Total GPU time: ~22 minutes.

**Wednesday:** Upscale winners with Topaz Gigapixel AI (6x model, face recovery off). Run through Agent 3. Typically 12-15 pass.

**Thursday:** Upload to Merch by Amazon, Redbubble, TeePublic via Merch Titans bulk uploader. SEO fields auto-filled from Agent 1 data.

**Friday:** Buffer day. Fix any rejected designs, test new niches.

## Numbers That Matter

| Metric | Manual Era | Agent Era |
|--------|------------|-----------|
| Designs/month | 12 | 28 |
| Avg revenue/design | $12 | $47 |
| Time per design | 3.5 hrs | 22 min |
| Rejection rate | 15% | 60% (pre-upload) |
| Monthly profit | $1,140 | $3,890 |

The 60% rejection rate looks bad until you realize it happens *before* upload. My manual rejection rate was 15% but those rejections came *after* listing—wasted keywords, wasted slots, algorithm penalties.

## One Honest Limitation

The agents cannot do **licensed IP adjacency**. I tried feeding "Harry Potter vibes but legal" to Agent 1. It generated concepts that *looked* safe but triggered Amazon's IP bot 40% of the time. Now I hard-filter any concept containing: "wizard," "hogwarts," "lightsaber," "marvel," "disney," plus 200+ terms from my blocklist. This kills 15% of otherwise profitable niches. I accept that loss rather than risk account termination.

## Tools Stack (Current Prices)

- GPT-4o API: $0.18/concept batch
- Midjourney Pro: $60/mo (unlimited relax mode)
- Topaz Gigapixel AI: $99 one-time
- Merch Informer API: $29/mo
- Merch Titans: $47/mo
- Notion: free tier sufficient
- **Total fixed monthly: $136**

Break-even at 3 designs sold. I average 28.

## Getting Started This Weekend

1. Get Midjourney Pro + GPT-4o API access
2. Copy my Agent 1 prompt into a custom GPT
3. Pick 3 niches you *actually know* (not "trending")
4. Run 15 concepts each. Pick 2 per niche.
5. Generate prompts. Make 8 images per prompt.
6. Upscale. Upload. Wait 30 days.

Don't build the full three-agent system until you've manually validated 10 designs. The agents amplify judgment—they don't replace it.

---

*Want the exact JSON schemas and Notion template? I've packaged them at [gumroad.com/l/tee-agents](https://gumroad.com/l/tee-agents) — $17, includes 50 proven prompt variations.*
