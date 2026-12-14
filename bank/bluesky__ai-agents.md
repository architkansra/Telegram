# AI agents

# AI Agents: What Actually Works After Six Months of Daily Use

I built my first agent in March. It was a disaster — infinite loops, hallucinated API calls, $40 in API costs before I killed it. Six months and roughly 200 agents later, here's what I'd tell my past self.

## The Architecture That Sticks

**Single-purpose agents beat generalists every time.**

My production fleet: a research agent (pulls papers, extracts methodology, outputs structured JSON), a code-review agent (runs on every PR, catches 60% of bugs before human review), a content-repurposing agent (turns transcripts into threads, LinkedIn posts, newsletters). Each does one thing. Each has a system prompt under 500 tokens.

The pattern: **input → tool use → structured output → validation → retry loop (max 3) → human escalation.**

## Tools That Earn Their Keep

- **LangGraph** for state machines — explicit control flow beats "let the LLM figure it out"
- **Pydantic** for every schema — if the agent can't validate its own output, it's not production
- **LangSmith** for tracing — I catch 90% of failures in the logs before users see them
- **Local evals** — 50 test cases per agent, run on every prompt change. No exceptions.

## The Cost Reality

Research agent: ~$0.12 per run (GPT-4o-mini, 8 tool calls average).
Code-review agent: ~$0.03 per PR (Claude Haiku, 2-3 passes).
Content agent: ~$0.08 per piece (GPT-4o, single pass with few-shot).

Monthly bill: ~$180 for 2,000+ agent runs. Cheaper than a part-time contractor, but only because I obsess over token budgets.

## The Honest Limitation

**Agents fail silently in ways humans don't.**

A human researcher says "I couldn't find that paper." An agent returns a plausible-looking summary of a paper that doesn't exist — complete with fake DOI, fake authors, real-sounding abstract. My validation layer catches ~95% of these. The 5% that slip through are the ones that look *too* reasonable to flag.

I still don't trust agents with publish/no-publish decisions. Human in the loop for final output. Always.
