# Agent pipelines

# Building Agent Pipelines That Actually Work in Production

I've spent the last three years building agent pipelines for everything from customer support triage to code review automation. The gap between a clever demo and a pipeline that survives production traffic is wider than most tutorials admit.

## What an Agent Pipeline Actually Is

An agent pipeline chains multiple LLM calls together where each step's output becomes the next step's input. Simple in concept. Brutal in practice.

My typical pipeline structure:
1. **Router** — classifies incoming request, picks the right specialist agent
2. **Context gatherer** — pulls relevant docs, past tickets, user history
3. **Specialist agent** — does the actual work (drafts response, writes code, analyzes data)
4. **Critic** — checks output against rules, flags hallucinations, verifies citations
5. **Formatter** — shapes final output for the destination (Slack, email, PR comment, API response)

Each step is its own prompt + model + tool config. They're not sharing context windows. They pass structured JSON.

## The Stack I Actually Use

**Orchestration:** LangGraph (not LangChain — the graph-based state machine handles cycles and retries correctly). I tried building my own orchestrator twice. Both times I reimplemented LangGraph poorly.

**Models:** 
- Router: `gpt-4o-mini` — 94% classification accuracy on my taxonomy, costs pennies
- Specialist: `claude-3.5-sonnet` for reasoning-heavy tasks, `gpt-4o` for code
- Critic: `gpt-4o-mini` with a strict system prompt — catches 87% of hallucinations in my eval set
- Formatter: `gpt-4o-mini` — deterministic, fast

**Observability:** LangSmith for tracing, custom Postgres tables for business metrics (resolution rate, escalation rate, cost per ticket).

**Eval:** A golden set of 200 representative inputs with expected outputs. Run nightly. If critic recall drops below 82%, the pipeline blocks deployment.

## Concrete Numbers From My Current Pipeline

**Customer support triage pipeline (live, 12K tickets/week):**

| Metric | Value |
|--------|-------|
| End-to-end latency (p95) | 3.2 seconds |
| Cost per ticket | $0.018 |
| Auto-resolution rate | 68% |
| Escalation to human | 22% |
| Incorrect auto-resolution (caught in audit) | 1.3% |
| Critic false positive rate | 4.1% |

The 1.3% incorrect auto-resolution is my error budget. I budget for it. Each one costs ~$45 in cleanup (human review + customer apology + retraining). At 12K tickets/week, that's ~$700/week. Cheaper than routing everything to humans.

## The Critic Pattern That Saved Me

Most people skip the critic. Don't.

My critic prompt template (simplified):

```
You are a quality auditor. Check the specialist's output against these rules:
1. Every factual claim must have a citation from the provided context. Flag uncited claims.
2. No invented API endpoints, function names, or config keys.
3. If the user asked for X and the output discusses Y without acknowledging X, flag it.
4. Tone must match the brand voice guide (attached).
5. Output JSON: {"pass": boolean, "issues": [{"severity": "block|warn", "message": "..."}]}

Context: {{context}}
User request: {{request}}
Specialist output: {{output}}
```

The critic runs on the *same* context the specialist saw. This is critical — if the critic has more context, it flags things the specialist couldn't know. If it has less, it misses hallucinations.

I run the critic **twice** with temperature 0 and 0.3. If either flags a block-severity issue, the pipeline escalates to human. Cost: ~$0.003 per ticket. Worth every cent.

## Routing: The Hidden Complexity

My router handles 47 categories. Started with 12. Categories split when:
- Specialist prompts diverged beyond 60% token overlap
- Error patterns differed (e.g., billing disputes need different context than technical bugs)
- Escalation rates differed by >15%

The router prompt includes **examples** — 3 per category, pulled from real tickets (PII stripped). Zero-shot routing was 71% accurate. Few-shot with examples: 94%.

I also learned: **never let the router output free text.** Force JSON with a constrained schema. `{"category": "billing_refund", "confidence": 0.92, "reasoning": "..."}`. Parse failures used to crash the pipeline. Now they default to "general_inquiry" with confidence 0.1 and always escalate.

## Context Gathering: The Performance Trap

First version: pull *everything* related. 50K tokens. Specialist timed out. Cost $0.12/ticket.

Current version:
1. Vector search (pgvector) — top 5 chunks, max 8K tokens
2. Keyword search (Postgres tsvector) — top 3 tickets, max 4K tokens  
3. User profile — last 3 orders, subscription tier, 2K tokens
4. Hard cap: 14K tokens total. Truncate oldest first.

Specialist gets a `context_budget` parameter. It learns to cite by chunk ID. Critic verifies citations exist in the provided context.

**Trade-off I accept:** Sometimes the answer is in chunk #6. The pipeline escalates instead of answering. That's the 22% escalation rate. I could raise the cap to 30K tokens, drop escalation to ~15%, but cost jumps to $0.045/ticket and latency to 6s. Not worth it for my volume.

## Retries and Fallbacks

Every step has:
- **Max 2 retries** with exponential backoff (1s, 3s)
- **Model fallback**: specialist tries Claude, falls back to GPT-4o, then escalates
- **Timeout**: 10s per step. Hard kill.

I log every retry and fallback. If a step retries >10% of the time in an hour, alert fires. Usually means the prompt is ambiguous or the model is degraded.

## The Honest Limitation

**Agent pipelines amplify prompt brittleness.**

A single-agent prompt that works 90% of the time becomes a 5-step pipeline where each step works 90% of the time. Overall reliability: 0.9^5 = 59%. You *must* invest in eval-driven prompt engineering for every step. There's no shortcut.

I spend ~40%
