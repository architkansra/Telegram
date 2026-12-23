# AI agents

# The AI Agent Reality Check After Building Three Production Systems

I've shipped three agent-based systems to production over the past two years. Here's what the tutorials don't tell you.

## The Architecture That Actually Works

**Orchestrator + Specialized Workers** beats monolithic agents every time.

My current setup: one lightweight orchestrator (≈200 lines) that routes tasks to 5-7 focused workers. Each worker has a single responsibility—code generation, API lookup, data validation, test writing, documentation. They share a Redis-backed context store. Total latency: 3-8 seconds per complex request.

The monolithic approach I tried first? 45+ second runs, hallucinated function calls, impossible to debug.

## Concrete Tools That Earn Their Keep

- **LangGraph** for state machines—explicit edges prevent infinite loops
- **Instructor** for structured outputs—pydantic models catch 90% of format errors before they propagate
- **LiteLLM** as the provider abstraction—swapped OpenAI → Anthropic → local Llama-3-70B in one config change
- **Logfire** for observability—traces every tool call, token count, retry

## The Hard Constraint Nobody Mentions

**Context window management is the real product work.**

Agents accumulate garbage context fast. My workers now implement explicit "summarize and forget" cycles every 3-4 turns. Without this, a 15-turn debugging session balloons to 120k tokens and the model starts hallucinating file paths from turn 2.

I built a small utility: `ContextCompressor` that extracts decisions, file changes, and test results into a structured summary, then truncates the raw history. Costs ~$0.02 per compression but saves $3-5 per run.

## One Honest Trade-off

**Deterministic workflows > autonomous agents for 80% of tasks.**

My code review agent? Deterministic pipeline: fetch PR → run linters → run tests → generate structured feedback. Zero agent reasoning. 100% reliable.

The "autonomous debugger" that explores a codebase to find root causes? That's the 20% where agents earn their keep. But it fails 15-20% of the time and needs human fallback.

## The Metric I Actually Track

**Cost per successful task completion** — not tokens, not latency.

My code generation worker: $0.18/task at 94% success rate.
My autonomous debugger: $2.40/task at 78% success rate.

The debugger is worth it for legacy codebases with no tests. For greenfield work? The deterministic pipeline wins.

---

*Building agents taught me that "agentic" is mostly a spectrum of how much context you let the model manage versus how much you structure yourself. The sweet spot moves based on task ambiguity, not model capability.*
