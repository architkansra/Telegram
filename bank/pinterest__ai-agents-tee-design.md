# AI agents tee design

# AI Agents for T-Shirt Design: My 6-Step Workflow That Ships Real Merch

I spent three months and roughly $140 figuring out how to use AI agents to design t-shirts that actually sell. Not mockups. Not "concept art." Physical shirts people pay for. Here's the workflow I landed on, including the parts that wasted my money.

## Why Agents, Not Single Prompts

A single prompt gives you one image. An agent can hold a brief, check its own output, request revisions, and assemble a print-ready file. That difference matters because t-shirt design has constraints a one-off generation ignores: print area limits, color count limits, transparent backgrounds, and typography legibility at small sizes.

My agent setup runs on three roles:

- **Brief agent** — takes a niche keyword and expands it into a mood board, color palette, and 3-5 motif ideas
- **Render agent** — generates candidates in a consistent style using the brief
- **QA agent** — checks output against a checklist and rejects failures before I ever see them

## The 6-Step Workflow

### 1. Pick a niche with a ceiling, not a ceiling with a niche

I start with Amazon Merch, Etsy, and Redbubble search autocomplete. I look for phrases with 3-8 word tails that suggest a real community: "left handed bass player shirt," "nurse appreciation gift for retiring coworker," "cat dad shirt funny." Then I check whether the top 10 results are all generic. If yes, there's room.

### 2. Write the brief like I'm hiring a designer

The brief agent prompt I use:

```
Niche: [phrase]
Audience: [who buys it]
Mood: [3 adjectives]
Palette: [4 hex codes max, or "any 3 colors"]
Constraints: transparent PNG, max 2 colors for screen print, readable at 3 inches wide, no copyrighted characters
Deliver: 3 distinct concepts, each with a one-sentence rationale
```

The "max 2 colors" line is the most important. Agents will happily generate 47-color gradients unless you stop them.

### 3. Generate with a locked style token

I use a consistent style phrase prepended to every render: "flat vector illustration, clean linework, 2-color palette, transparent background, no gradients, no photorealism." Locking this took me from "random AI art" to "looks like a real tee brand" across about 40 generations of trial.

### 4. QA agent filters before human eyes

My QA checklist runs automatically:

- Is the background fully transparent? (check alpha channel)
- Are there more than 2 colors? (reject)
- Is any text readable at thumbnail size? (test at 100px wide)
- Does it contain recognizable brand marks or characters? (reject)
- Is there a focal point in the upper chest area? (reject if centered low)

This cut my manual review time from ~20 minutes per design to about 3 minutes.

### 5. Upscale and separate

Accepted designs go through a 4x upscaler, then into a vectorizer. I use Vectorizer.ai for clean paths and then manually fix any node mess. Screen printers need vector or 300 DPI raster at final size. I deliver both.

### 6. Mockup and list

I mock up on 3 shirt colors (white, black, heather) using a consistent template. Listing goes live with the same title formula: "[Niche phrase] | [Style descriptor] | [Recipient gift angle]." Three angles per design, not three separate designs.

## Numbers From My First 90 Days

- 47 concepts generated
- 11 passed QA
- 6 listed (5 were too similar to existing listings)
- 14 shirts sold across all platforms
- Revenue: $312
- Cost: $140 (agent API, upscaler credits, vectorizer, mockup tool)
- Net: $172

Not life-changing. But the 6 listed designs keep selling without new work, which is the point.

## The Honest Limitation

The agent cannot feel whether a design is funny. It can check "is this a joke format" but not "will a nurse laugh at this at 2am on a Tuesday." Three of my best-sellers came from me rewriting the agent's captions by hand. The agent gets you 80% of the way to a publishable design; the last 20% — the emotional punchline, the timing, the cultural read — is still human work. I budget 15 minutes per design for that layer and it's the highest-leverage 15 minutes in the whole workflow.

## Tools I Actually Use

- Brief and QA agents: Claude API with structured output
- Render: Midjourney v6 (style lock) or Recraft (vector-native, cleaner for print)
- Upscale: Topaz Gigapixel
- Vectorize: Vectorizer.ai
- Mockups: Placeit
- Listing: Merch by Amazon + Etsy + Redbubble simultaneously

## One Thing I'd Do Differently

I'd start with Recraft for renders instead of Midjourney. Midjourney's outputs are gorgeous but need heavy cleanup for print. Recraft's vector-native output saves about 20 minutes of cleanup per design, which over 47 concepts is real money. Switching cost me nothing to learn and gained me a full evening back.

If you build this workflow, run it for 30 designs before judging results. The first 10 are calibration. The next 10 are finding your niche. Designs 21-30 are where the agent's consistency starts paying off.
