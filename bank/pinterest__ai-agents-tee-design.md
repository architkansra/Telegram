# AI agents tee design

# AI Agent T-Shirt Designs That Actually Sell on Print-on-Demand

I've listed 140+ AI-agent-themed tees across three POD platforms over the past couple of years, and the ones that moved were never the obvious robot-face prints. They were the quiet, insider-joke designs that only someone who works with agents daily would recognize. Here's the exact workflow I use to design, test, and scale them.

## The Niche Signal I Look For

Before I open any design tool, I check whether the phrase has a community behind it. "Agent" alone is too broad. "Agentic workflow," "tool-calling," "multi-agent system," "agent loop," "RAG chain," "function calling" — these all have distinct Reddit and Discord communities that buy merch as identity markers, not as novelty items. I run a quick search across r/LocalLLaMA, r/MachineLearning, and the LangChain Discord. If a phrase shows up in at least three separate threads with genuine discussion (not just a meme), it's a candidate.

The strongest sellers use terminology that sounds slightly wrong to outsiders but perfectly right to insiders. A shirt reading "I don't trust the agent with prod" outperformed "AI Agent" by roughly 4x in my testing.

## Design Direction: Three Formats That Work

**Format 1 — Code-snippet aesthetic.** A minimal monospace block on a dark tee. I use a real, slightly broken agent loop — something like:

```
while not done:
    thought = agent.think()
    action = agent.act(thought)
    observation = tool.run(action)
    if observation.error:
        agent.panic()
```

The humor lands because every practitioner has lived this. Font: JetBrains Mono or SF Mono, 14–18pt, off-white on charcoal. No glow effects, no gradients. Clean.

**Format 2 — Diagram minimalism.** A single-line-flow agent architecture: user → planner → tool → memory → response, drawn in thin vector lines. I build these in Figma with a 2pt stroke, no fills, on a muted sage or terracotta tee. These sell to the "I build things" crowd who want subtle.

**Format 3 — Typographic deadpan.** One line of text, perfectly set. Examples that moved: "The agent hallucinated and so did I," "My agent has more tools than I do," "Prompt in, vibes out." These live or die on kerning and color choice. I keep the palette to two colors max and test the mockup at thumbnail size before committing.

## The Toolchain

- **Midjourney v6** for concept exploration only — never final art. I generate 16 variations per concept, pick the strongest composition, then redraw by hand or in vector.
- **Figma** for all final artwork. Vector keeps the print crisp at 300dpi and lets me export clean transparent PNGs.
- **Remove.bg or Photopea** for isolating elements when I do use raster.
- **Printful and Merch by Amazon** as the two POD backends. Printful for Etsy (higher margin, better quality control), Amazon for volume.

I export at 4500x5400px (15x18in at 300dpi), RGB color profile, transparent background. File size usually lands 4–8MB.

## Pricing and Margin Math

On a standard unisex tee:
- Printful base cost: ~$12.45 including print and fulfillment
- My retail: $24.99
- Platform fees + payment processing: ~$4.20
- Net per unit: ~$8.34

That margin only works if the design converts. I set a kill threshold: if a design gets 200+ impressions and zero sales over 14 days, I retire it. If it gets 1 sale in that window, I keep it and iterate the colorway.

## Listing Optimization

Title formula: [Core phrase] + [Design style] + [Audience]. Example: "Agentic Workflow Tee — Minimalist Code Shirt for ML Engineers."

Tags: I use all 13 Etsy tags, mixing broad ("AI shirt") with long-tail ("multi agent system tshirt," "langchain developer gift"). Long-tail tags convert at 3–5x the rate of broad ones in my data.

The first photo is the mockup on a real-looking model. The second is a flat lay with the design centered. The third shows the print detail at 100% crop. I never lead with a blank product shot.

## The Iteration Loop

Every 30 days I pull sales by design, rank by revenue per impression, and produce three variations of the top performer: a new colorway, a cropped version, and a "developer" variant (darker, more technical). This compounds. My top five designs generate roughly 70% of revenue, so protecting and refreshing them matters more than chasing new ideas.

## Honest Limitation

The niche is small and trend-dependent in a subtle way. Agent terminology shifts fast — "RAG" was hot, then "agentic," now people say "tool use." A design that sells well now can feel dated in six months, and unlike evergreen niches (cats, coffee), I can't set it and forget it. The ongoing content maintenance is the real cost here. If I stop refreshing, revenue decays roughly 8–12% per quarter. I budget two hours a week for trend-watching and variant production, and that's the honest price of staying in this lane.
