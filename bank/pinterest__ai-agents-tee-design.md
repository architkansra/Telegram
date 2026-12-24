# AI agents tee design

# Designing AI Agents Tees That Actually Sell on Pinterest

I spent three months testing AI-agent-themed t-shirt designs across two print-on-demand stores before I figured out what moves. The short version: the designs that sold were never the ones I thought were clever. They were the ones that felt like inside jokes only people building agents would understand.

Here's the system I landed on.

## What Actually Works for This Niche

AI agents are a narrow audience. You're selling to developers, indie hackers, and the small slice of tech-forward professionals who know what an agent loop is. That's a feature, not a bug — narrow niches convert well on Pinterest because the algorithm can find them precisely.

The designs that got saves and clicks fell into three buckets:

1. **Tool-call humor.** "I asked my agent to fix the bug. It opened 47 PRs." Text-heavy, monospace font, black on off-white.
2. **Architecture diagrams as art.** Clean vector line art of an agent loop — Observe, Think, Act, Repeat — with one element slightly wrong for comic effect. The "slightly wrong" part is what gets shared.
3. **Status/error message shirts.** Designs that look like terminal output: `[ERROR] human intervention required` or `agent.status = "reasoning..."`. These read as identity statements.

What did not work: generic robot illustrations, "AI is the future" slogans, anything that looked like it was designed for a tech conference swag bag. Those got zero traction.

## My Design Process

I work in Figma for layout and use Midjourney for base imagery, then clean everything up by hand. Here's the actual workflow:

**Step 1: Pick a concept from real pain.** I keep a running note of frustrations from my own agent-building — tools that loop forever, context window overflow, the agent confidently doing the wrong thing. Each frustration becomes a shirt. The best ones come from moments where I laughed at my own code.

**Step 2: Sketch the layout in Figma.** I set up artboards at 4500×5400 pixels (standard for most print-on-demand platforms). Safe zone for chest placement is roughly 14×16 inches centered. I keep all critical text inside that zone.

**Step 3: Generate base imagery if needed.** For the architecture-diagram shirts I draw everything by hand in Figma using the 1px stroke weight. For the humor shirts I sometimes use Midjourney to generate a simple illustration — a frustrated robot at a desk, a tangled flowchart — but I always run it through a vectorization pass in Vectorizer.ai before placing it on the design. Raster art on POD tees looks cheap.

**Step 4: Typography.** This is where most AI merch fails. I use JetBrains Mono for anything code-adjacent. For slogans I use Inter at 700 weight with tight letter-spacing (-2%). I never use more than two fonts per design.

**Step 5: Color.** Two colors maximum per design. Black and off-white is the safest combo and it's what sells. I've tested navy, charcoal, and forest green as second options — charcoal performs second-best. Bright colors almost never sell in this niche.

**Step 6: Mockup and export.** I use Placeit for mockups because the lighting is consistent. Export at 300 DPI, PNG with transparent background, under 25MB.

## Pinterest Pin Strategy for These Designs

The pin is more important than the shirt. A mediocre design with a great pin outsells a great design with a mediocre pin every time.

**Image specs:** 1000×1500 pixels (2:3 ratio). I create these in Canva using a template I built once and reuse. The template has the mockup photo on top, a bold text overlay, and a small badge in the corner.

**Text overlay formula:** [Specific pain point] + [implied solution]. Examples:
- "When your agent loops 47 times before asking for help"
- "Your agent has a plan. It's wrong. But it has a plan."
- "I gave my agent access to production. What could go wrong."

**Description:** 150-200 characters. Include the keywords "AI agent shirt," "developer tee," "programmer gift" — but write them into a sentence, not a keyword list. Pinterest's algorithm reads natural language better than stuffed keywords.

**Boards:** I pin to three boards — "Developer Humor," "AI Builder Stuff," and "Tech Gift Ideas." The third board is where most of my sales come from. People buy these as gifts for developers more often than developers buy them for themselves.

**Posting cadence:** One pin per design, then re-pin the same image to a different board 7-10 days later. I create 2-3 new designs per month. That's enough to maintain growth without burning out.

## Pricing and Margins

I price at $24.99 for a standard tee. My supplier cost is $11.40 per unit (Gildan 64000, the soft style). That leaves $13.59 before platform fees and advertising. After Etsy fees I net about $9.20 per shirt.

I don't run paid ads on Pinterest for these. Organic reach in this niche is strong enough that paid would eat the margin. The exception: if a design gets over 50 saves in its first week, I'll put $5/day behind it for 10 days. That usually doubles the organic velocity.

## The Honest Trade-off

Here's the limitation I have to own: this niche has a ceiling. The total addressable audience of people who understand agent-loop humor is small, and Pinterest's algorithm will eventually saturate them. I've seen growth flatten after about 8 months per store. The fix is to expand horizontally — same humor style, applied to adjacent niches like DevOps, data engineering, or LLM fine-tuning — rather than trying to deepen the agent niche.

Also, trend-chasing doesn't work here. I tried making a shirt referencing a popular agent framework name and it sold 4 units total. The humor has to be structural — about the experience of building agents — not topical. Topical humor dies in 3 weeks. Structural humor sells for years.

## Quick-Start Checklist

- Figma artboard at 4500×5400px, 300 DPI
- 2 colors max, black and off-white preferred
- JetBrains Mono or Inter, never both
- Vectorize all imagery before export
- Pin at 1000×1500 with text overlay
- Price at $24.99, don't discount below $22
- 2-3 new designs per month, re-pin after 7-10 days
- Track saves per design
