# AI agent workflows

# Building Reliable AI Agent Workflows That Actually Ship

I spent six months last year debugging an agent that kept hallucinating API parameters. The fix wasn't a better prompt. It was adding a validation layer that caught bad calls before they hit production. That pattern—guardrails over wishful thinking—is what separates demos from systems you can trust.

## The Architecture That Works

My production agents follow a four-stage pipeline:

**1. Planner** — Breaks the user request into discrete, ordered steps. Each step gets a tool assignment and success criteria. I use a small LLM (Llama-3-8B or GPT-4o-mini) for this. It's fast, cheap, and the structured output is parseable.

**2. Executor** — Runs one step at a time. No parallel execution. No branching. If step 3 fails, the whole run stops. This constraint feels limiting until you debug a race condition at 2 AM.

**3. Validator** — Every tool output passes through a schema check (Pydantic models) and a semantic check (a second LLM call asking "does this answer the step's success criteria?"). The semantic check catches the cases where the schema passes but the answer is nonsense.

**4. Reflector** — After completion or failure, a summary gets written to a local SQLite database: request, plan, actual steps taken, tool outputs, validation results, final outcome. This is your debugging goldmine.

## Concrete Tool Choices

| Layer | Tool | Why |
|-------|------|-----|
| Orchestration | LangGraph | Explicit state machine, not hidden chains |
| Validation | Pydantic + Instructor | Structured outputs with retries |
| Observability | Logfire (or plain JSONL to file) | Traces every decision point |
| Local dev | Ollama + LangGraph Studio | Zero-cost iteration loop |

I run the planner and validator on local models via Ollama. The executor calls real APIs. This keeps costs predictable—roughly $0.002 per agent run at current token prices.

## A Real Failure Mode

Last quarter an agent deleted a customer's test database because the planner interpreted "clean up old records" as "drop tables older than 30 days." The validator passed because the SQL syntax was valid. The semantic check asked "did this clean up old records?" and the executor truthfully said yes.

Fix: added a **destructive-action allowlist**. Any step tagged `destructive: true` requires human approval before execution. The planner now emits that tag automatically for DROP, DELETE, TRUNCATE, and any API call with `method: "DELETE"`.

## The Honest Trade-off

This architecture adds latency. A simple three-step task takes 8–12 seconds end-to-end (planner ~1s, three executor+validator cycles ~2.5s each, reflector ~0.5s). For user-facing chat, that feels slow. I mitigate by streaming the plan immediately so users see progress, but the fundamental latency floor is real.

If you need sub-second responses, this pattern isn't for you. Use a single LLM call with function calling instead.

## What I'd Build Next

A **replay harness** that takes any logged run, swaps the executor for a mock, and re-runs the planner/validator/reflector against fixed inputs. That would let me regression-test prompt changes against 500 real historical cases without burning API credits.

---

*Running this in production since January. The SQLite log has 12,847 entries and counting.*
