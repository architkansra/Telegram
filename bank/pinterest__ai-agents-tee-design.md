# AI agents tee design

# How I Use AI Agents to Design Tees That Actually Sell

I've been designing print-on-demand tees for about three years now. The first two years I did everything by hand — sketching concepts in Procreate, vectorizing in Illustrator, mocking up in Photoshop. I was producing maybe four designs a week, and of those, maybe one had real sales potential. Then I started building AI agent workflows, and my output jumped to fifteen to twenty designs a week without sacrificing quality. Here's the exact system I use.

## The Agent Stack

I run three specialized agents, each handling a different phase. I built these using LangChain with Claude as the underlying model, but you could replicate the logic with simpler tools.

**Agent 1 — Trend Researcher.** This agent scrapes Etsy, Amazon Merch, and Redbubble for bestselling tee keywords in a given niche. I feed it a niche like "cat dad" or "hiking puns" and it returns a ranked list of phrases, color palettes, and style directions with estimated competition levels. It outputs a JSON file I review manually.

**Agent 2 — Concept Generator.** Takes the research output and generates thirty to forty raw design concepts as text prompts. I instruct it to vary typography, illustration style, and layout composition. Roughly a third are garbage, a third are mediocre, and a third are genuinely good starting points.

**Agent 3 — Design Refiner.** Takes the best concepts and produces the actual image files using DALL-E 3 for illustration and Midjourney for textural elements. It also generates color variations and checks contrast ratios for print viability.

## The Workflow Step by Step

1. **Niche selection.** I pick a niche based on my existing sales data. If "fishing humor" sold well last month, I drill deeper into sub-niches like "bass fishing" or "fly fishing puns."

2. **Research run.** Agent 1 runs for about ten minutes and returns its JSON. I spend five minutes reviewing and cutting anything that feels oversaturated.

3. **Concept batch.** Agent 2 generates forty concepts in about two minutes. I scan them visually and star my favorites — usually eight to twelve.

4. **Image generation.** Agent 3 produces the starred concepts at 4500x5400 pixels, which is my standard print resolution for Merch by Amazon. I request three colorway variations per concept.

5. **Manual cleanup.** This is where I still spend real time. I open each file in Photoshop, clean up artifacts, adjust colors for DTG printing, and add my signature border treatment. About five minutes per design.

6. **Mockup and upload.** I use Placeit for mockups and upload to Merch, Etsy, and Redbubble with SEO-optimized titles and tags.

## The Honest Limitation

Here's the trade-off nobody talks about: AI agents are terrible at understanding what makes a tee design *wearable*. They'll generate something that looks great on screen but reads as a poster, not a shirt. A good tee design has negative space, a clear focal point, and works at small scale in a product thumbnail. I still reject about forty percent of agent-generated concepts for this reason. The agents handle volume and ideation; I handle the taste filter. If you let the system run fully automated, you'll end up with a catalog of clever graphics that nobody wants to wear.

## Results

After six months running this workflow, my monthly revenue from print-on-demand tees tripled. More importantly, my time investment dropped from twenty-five hours a week to about eight. The agents don't replace my design sense — they give me more raw material to apply it to.
