# AI workflows

# How I Built an AI Workflow That Actually Saves Me 12 Hours a Week

I spent three months trying to automate my content research process with ChatGPT alone. The problem wasn't the model—it was that I kept treating it like a search engine instead of a pipeline component.

Here's the workflow that finally stuck, the tools that make it run, and where it still breaks.

## The Pipeline Architecture

**Stage 1: Ingestion (30 minutes setup, runs daily)**
- RSS feeds from 47 sources feed into a Notion database via Make (formerly Integromat)
- Filter: only items published in the last 24 hours with >500 words
- Cost: $9/month on Make's Core plan, handles ~2,000 operations/month

**Stage 2: Triage (automated)**
- GPT-4o-mini classifies each item: "deep-dive," "reference," or "discard"
- Prompt includes my specific beat definitions: "B2B SaaS pricing models," "developer tooling adoption curves," "API business models"
- Discard rate: ~73%. Deep-dive rate: ~8%. Reference: ~19%

**Stage 3: Synthesis (my 20 minutes daily)**
- Deep-dive items get a structured extraction prompt: problem, solution, metric, counterargument, source quality score (1-5)
- Output lands in a Notion table with relation properties linking to my project databases
- I review 8-12 items over coffee. Total decision time: ~90 seconds each

**Stage 4: Asset Generation (batched weekly)**
- Friday afternoon: run a Notion button that triggers a Make scenario
- Pulls all "approved" items from the week, feeds to Claude 3.5 Sonnet with a 2,000-token context window
- Generates: one-pager briefs, tweet threads, LinkedIn carousels, outline skeletons
- Cost: ~$0.40 per week in API calls

## The Tools That Earn Their Keep

| Tool | Monthly Cost | Role |
|------|-------------|------|
| Make (Core) | $9 | Orchestration, 2,000 ops |
| Notion (Plus) | $10 | Database, review UI, buttons |
| OpenAI API | ~$3 | Triage (GPT-4o-mini) |
| Anthropic API | ~$2 | Synthesis (Claude 3.5 Sonnet) |
| **Total** | **~$24** | |

I tried Zapier first. Hit the 100-task limit in week two. Make's visual builder lets me see the whole DAG and debug failed runs in seconds.

## The Prompt That Made It Work

The triage prompt is 347 words. Here's the skeleton:

```
You are a research analyst for [my specific beat]. 
Classify this article as: DEEP_DIVE, REFERENCE, or DISCARD.

DEEP_DIVE criteria:
- Contains original data, framework, or counter-narrative
- Directly applicable to [my current projects: list 3-5]
- Source quality ≥ 4/5 (tier 1: primary research, tier 2: practitioner case study)

REFERENCE criteria:
- Useful background, definitions, or survey data
- No original insight but citable

DISCARD everything else.

Output JSON only: {"classification": "...", "confidence": 0.XX, "reason": "..."}
```

The `confidence` field lets me auto-approve anything >0.85 and only review the borderline cases. Cuts my review time by 60%.

## Where It Still Breaks

**The honest trade-off:** This workflow creates a false sense of coverage.

Because the triage model optimizes for "looks relevant to my beats," it systematically misses:
- Adjacent-field insights that don't match my keywords (e.g., a logistics paper that reframes API rate-limiting)
- Weak-signal early work from unknown authors
- Contrarian takes that use unfamiliar vocabulary

I caught this when a colleague sent me a paper on queueing theory applied to LLM inference—my pipeline had discarded it as "academic CS." It ended up reshaping how I think about token budgets.

**Mitigation:** Once a month, I run a "blind spot" pass—feed 50 random discarded items to a different prompt asking "what did we miss?" Costs $0.80. Finds 1-2 gems per month.

## The Numbers After 8 Weeks

- Articles ingested: ~11,200
- Deep-dives surfaced: 89
- Assets generated: 34 briefs, 12 tweet threads, 8 carousels, 6 outline skeletons
- Time spent: ~2.5 hours/week (down from 14.5)
- False negatives caught in blind-spot pass: 14
- False positives (wasted review time): ~3/week

## If You're Building This

Start with just Stage 1 and 3. Manual triage for two weeks teaches you what "relevant" actually looks like in your domain. Then automate the classification with your refined criteria.

Don't optimize the prompt before you have 50 hand-labeled examples. I wasted a week tuning a prompt on synthetic data. The real examples revealed edge cases no amount of prompt engineering would have caught.

The workflow isn't magic. It's a filter that lets me spend my attention on the 8% that matters—provided I remember to check what the filter threw away.
