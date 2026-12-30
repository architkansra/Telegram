# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months last year debugging a document-processing pipeline that kept hallucinating invoice totals. The fix wasn't a better prompt—it was restructuring the workflow so no single agent carried the full cognitive load.

## The Architecture That Works

My production workflows follow a pattern: **specialist agents + a router + a verifier**. Three roles, each with a single responsibility.

**Router agent** — Classifies incoming tasks and dispatches to specialists. Mine runs on a fine-tuned Llama-3-8B that costs $0.0002 per classification. It handles 94% of routing correctly; the other 6% fall through to a human review queue.

**Specialist agents** — One per domain. Invoice extraction, contract review, compliance checking. Each gets a 2,000-token system prompt with 15 few-shot examples, temperature 0.1, and a JSON schema constraint. They don't reason broadly—they execute narrow transforms.

**Verifier agent** — Runs the same task with a different model (GPT-4o-mini vs Claude-3.5-Sonnet) and compares outputs. Disagreements trigger escalation. This catches 87% of hallucinations before they reach downstream systems.

## Concrete Numbers From Production

| Metric | Before Verifier | After Verifier |
|--------|-----------------|----------------|
| Hallucination rate | 12.3% | 1.6% |
| Human review queue | 340/day | 42/day |
| Cost per 1k documents | $180 | $290 |

The verifier adds 40% latency and 60% cost. Worth it for financial documents. Not worth it for internal memo summarization—I disable it there.

## The Tooling Stack

- **Orchestration**: LangGraph (not LangChain—graph state management matters at scale)
- **Observability**: LangSmith + custom PostgreSQL audit tables logging every agent decision
- **Evaluation**: 2,400 golden-set test cases run nightly via GitHub Actions
- **Deployment**: Fly.io machines with 8GB RAM, cold start ~2.3s

## One Trade-off I Accept

**Context window fragmentation.** Each specialist sees only its slice. The invoice agent never sees the contract terms that might explain a line item. I've tried shared context windows—cost explodes, latency doubles, marginal accuracy gain. So I accept occasional "technically correct but contextually wrong" outputs and handle them in post-processing rules.

## What I'd Tell My Past Self

Start with the verifier. Not the router, not the fanciest specialist. Build the disagreement-detection loop first. Everything else is optimization.
