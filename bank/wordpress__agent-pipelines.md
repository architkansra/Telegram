# Agent pipelines

# Building Agent Pipelines That Actually Work in Production

I spent six months last year debugging a pipeline that looked perfect on paper. Three agents: a planner, a researcher, and a writer. Each worked fine in isolation. Chained together, they produced hallucinated citations, infinite loops, and a $400 OpenAI bill in one afternoon.

Here's what I learned building pipelines that survive contact with real workloads.

## The Architecture That Held Up

My current production pipeline handles 200+ requests daily across content research, code review, and data extraction. The structure:

**Orchestrator** (single entry point) → **Specialist agents** (parallel where possible) → **Validator** → **Aggregator**

The orchestrator does one thing: route and enforce timeouts. It doesn't reason. It doesn't retry. It passes context and collects results. Every specialist agent is stateless and idempotent—same input, same output, no side effects.

## Concrete Stack Choices

- **Orchestration**: LangGraph (not LangChain's older chains—the graph model handles cycles and conditional edges cleanly)
- **Model routing**: LiteLLM proxy. GPT-4o for planning, Claude 3.5 Sonnet for coding tasks, Haiku for classification/extraction. Cuts cost 60% vs single-model approach.
- **State persistence**: Redis with 4-hour TTL. Survives pod restarts, lets me inspect intermediate state when debugging.
- **Observability**: LangSmith traces + custom Prometheus metrics on token spend, latency p95, and validator rejection rate.

## The Validator Pattern That Caught 94% of Failures

Each specialist output passes through a validator agent before aggregation. Not an LLM judge—a deterministic schema check plus a lightweight LLM consistency check.

```python
# Simplified validator signature
def validate_output(agent_name: str, output: dict, context: dict) -> ValidationResult:
    # 1. Schema validation (pydantic)
    # 2. Cross-field consistency (e.g., cited sources exist in context)
    # 3. Semantic sanity (LLM: "does this answer the original query?")
    # 4. Returns {valid: bool, errors: list, corrected_output: dict | None}
```

The corrected_output field lets the validator fix minor issues (formatting, missing required fields) without a full retry loop. Reduced retries from 3.2 per request to 0.4.

## Parallelization That Didn't Break Things

Initially I ran all specialists in parallel. Race conditions on shared context, token budget explosions, cascade failures.

Now: **dependency graph with explicit fan-out/fan-in**.

```
Planner → [Researcher, CodeAnalyzer] → FactChecker → Writer
                ↓
            Validator (each)
```

Researcher and CodeAnalyzer run parallel. FactChecker waits for both. Writer waits for FactChecker. Each branch has its own token budget (enforced at orchestrator level).

## The Honest Trade-off

**Latency**. A single-request pipeline takes 12-18 seconds end-to-end. The validator adds 2-3 seconds. Parallel branches help, but the sequential dependencies (planner → specialists → validator → aggregator) create a hard floor.

For user-facing chat, that's too slow. I run a "fast path" for simple queries: single agent, no validator, 2-3 seconds. The full pipeline triggers only when the classifier detects multi-step complexity. Adds routing logic, but keeps 70% of requests fast.

## What I'd Do Differently

I'd build the validator as a separate microservice from day one. Coupling it to the orchestrator made testing painful—every validator change required full pipeline redeploy. Now it's a gRPC service with its own deploy cycle. Should have started there.

## One Debugging Trick Worth Stealing

Log the **full prompt + completion + validator decision** for every agent call, indexed by request ID. When something breaks, I grep the request ID and see the exact chain. No sampling. Full fidelity. Storage costs ~$15/month for our volume. Best debugging investment I made.
