# AI agents

# What I Actually Use AI Agents For (And What Still Frustrates Me)

I've been running a small content agency for three years. Six months ago I started letting agents handle the repetitive parts of my workflow. Here's the honest breakdown.

## What Works

**Research compilation.** I feed an agent a topic — say, "email deliverability best practices 2024" — and it pulls 40-50 sources, extracts the recurring recommendations, and outputs a structured brief with citations. Saves me 2-3 hours per piece. I use a custom LangGraph setup with Tavily search and a local Llama 3.1 70B for synthesis.

**First-draft scaffolding.** The agent takes my brief, my style guide (a 12-page markdown file), and my last 20 published pieces as few-shot examples. It produces a 2,000-word draft that's about 60% usable. I rewrite heavily, but the structure and research integration are solid.

**Repurposing pipelines.** One article → Twitter thread, LinkedIn post, newsletter section, three TikTok scripts. The agent knows each platform's constraints. I review and post. What used to take 90 minutes now takes 15.

## The Setup That Stuck

```
Orchestrator (LangGraph) → Specialist agents:
  ├─ Researcher (Tavily + Firecrawl)
  ├─ Drafter (Claude 3.5 Sonnet via API)
  ├─ Formatter (platform-specific templates)
  └─ QA (custom rule engine + LLM judge)
```

Total monthly API cost: ~$180. I run the orchestrator locally on a Mac Studio. No cloud orchestration fees.

## The Limitation Nobody Talks About

**Context decay across long tasks.** My research agent handles 50 sources fine. But ask it to maintain a coherent argument across a 5,000-word white paper with 200 citations, and it starts contradicting itself by section three. The context window *looks* big enough. In practice, attention degrades.

Workaround: I chunk everything. Research → outline → section-by-section drafting → stitch → human edit. It's not "set and forget." It's "delegate and supervise."

## What I Wouldn't Automate

Client calls. Strategy decisions. The judgment call on whether a piece needs a contrarian angle or a safe explainer. Agents don't know the client's politics, their last failed campaign, or the unspoken dynamic in their marketing team.

---

**Bottom line:** Agents replaced my $2,000/month freelance researcher and cut my drafting time by 65%. They didn't replace *me*. The supervision layer is the job now.
