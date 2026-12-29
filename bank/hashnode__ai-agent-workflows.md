# AI agent workflows

# I Built a 4-Agent Research Pipeline That Actually Catches Its Own Mistakes

I spent three weekends last year wiring together agents that kept confidently handing me wrong numbers. The fix wasn't a better model. It was making them argue with each other.

Here's the workflow I run now for any research task that touches real money: a **planner**, a **researcher**, a **critic**, and a **synthesizer**, each with a narrow job and a hard token budget. It cost me about $0.40 per run on GPT-4o-class models and it cut my factual error rate from "embarrassing" to "I still check, but rarely find anything."

## The shape of the pipeline

```
Planner → Researcher (×N queries) → Critic → Synthesizer → Final
```

Each arrow is a plain function call. No framework. I tried LangGraph first and spent more time debugging graph state than writing prompts. Plain Python functions with explicit JSON handoffs are boring and that's the point.

**Planner.** Takes my one-line task and emits a JSON list of 3–5 sub-questions, each with a search query string. I cap it at 5 because past that the researcher starts repeating itself. Prompt rule that matters most: "If two sub-questions would use the same search query, merge them."

**Researcher.** One agent per sub-question, run in parallel with `asyncio.gather`. Each gets a search tool (I use Brave Search API, $5/mo for 2000 queries) plus a fetch tool that strips HTML to markdown. Hard limit: 4 searches and 2 fetches per sub-question. Without the cap, one agent once did 19 searches and produced a 6,000-token answer that contradicted itself. Cap plus a strict output schema: `{"claims": [...], "sources": [...], "confidence": 0-1}`.

**Critic.** This is the piece that actually moved the needle. It receives all researcher outputs and is told: "Find three claims that are either unsupported, conflated, or where two researchers disagree. Quote them." It must return at least one issue or explicitly say "no issues found" with a reason. I added that "no issues found" escape hatch after the critic started inventing problems to satisfy the prompt. Without the escape hatch it hallucinated critiques about 1 in 6 runs.

**Synthesizer.** Gets the researchers' claims plus the critic's issues. Told to drop or hedge any claim the critic flagged, and to prefer sources that appear in two researchers' outputs. Final output is markdown with inline source links.

## The numbers that made me keep it

- Average run: 11 LLM calls, ~42k input tokens, ~4k output tokens.
- Wall time: 35–50 seconds (researchers run in parallel; critic and synthesizer are sequential).
- Cost at GPT-4o pricing: roughly $0.35–$0.45.
- On a 50-question eval set I built (things like "What's the current pricing for X", "Which library version supports Y"), error rate dropped from ~22% on a single-agent-with-search setup to ~7%.
- The critic caught a real contradiction in about 60% of runs where researchers disagreed. In the other 40%, the synthesizer's "prefer sources appearing twice" rule handled it.

## Three prompt rules I won't skip again

1. **Force structured output at every handoff.** Free prose between agents is how errors propagate. JSON with a schema, parsed with `pydantic`, failed-fast on parse error. A retry loop of one on parse failure; if it fails twice, abort the run rather than ship garbage.

2. **Give each agent a one-line identity and nothing else.** "You are a critic. You find errors." Not "You are an expert researcher with 20 years of experience..." — that padding increased sycophancy in my tests. Short role descriptions produce sharper behavior.

3. **Log every intermediate output to disk.** I write each agent's output to `runs/<timestamp>/<agent>.json`. When something's wrong in the final, I can replay from any stage without re-paying for the search calls. This saved me roughly $30 in debugging over two months.

## The honest limitation

The pipeline is slow and expensive for trivial questions. Asking "what's the capital of France" costs $0.40 and 40 seconds when a single call would do it in 2 seconds for $0.0003. I added a cheap router in front: a small model classifies the task as "simple lookup" vs "multi-source research" and only routes the latter through the pipeline. That cut average cost per task by about 60% across my actual usage, but it introduced a new failure mode — the router sometimes misclassifies a genuinely complex question as simple. I check the router's decisions weekly and it's wrong about 4% of the time. That 4% is the price I pay for the savings, and I've decided it's worth it.

## What I'd do differently starting over

Skip the framework question entirely. Don't prototype with a single agent and "add critics later" — the critic's prompt only works because the researchers emit structured claims; retrofitting that onto free-text researchers is painful. Design the handoff schema first, then the agents.

If you build something like this, the thing to steal isn't the four-agent split. It's the critic with a mandatory "no issues found" escape hatch. That single change did more for reliability than any model upgrade I've tried.
