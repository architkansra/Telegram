# Agent pipelines

# Building Agent Pipelines That Actually Ship

I spent six months last year debugging a pipeline that worked perfectly in testing but collapsed the moment real traffic hit it. The problem wasn't the agents themselves — it was how I stitched them together.

## The Architecture That Held Up

My current production pipeline runs three specialized agents in sequence: a classifier, an extractor, and a validator. Each one does exactly one thing well.

**Classifier** — Routes incoming requests to the right workflow. I use a fine-tuned DistilBERT model hosted on a single GPU instance. Costs about $12/month on RunPod. Latency averages 45ms per request.

**Extractor** — Pulls structured data from unstructured input. This is a Llama-3-8B-Instruct model with a strict JSON schema enforced via outlines library. The schema validation catches 94% of hallucination attempts before they reach the validator.

**Validator** — Runs deterministic checks: regex patterns, range validations, cross-field consistency rules. Zero LLM calls here. Pure Python. This step processes 2,000 requests per second on a single CPU core.

## The Glue That Matters

Most tutorials show you how to call an API. They skip the parts that break in production.

**Request ID propagation** — Every request gets a UUID at the entry point. That ID travels through logs, metrics, and error reports across all three agents. When something breaks at 3 AM, I trace the full path in 30 seconds instead of 30 minutes.

**Structured logging with context** — I log JSON with fields: `request_id`, `agent_name`, `latency_ms`, `tokens_in`, `tokens_out`, `status`. No free-text messages. This lets me query "show me all classifier errors where latency > 500ms" in Grafana without parsing logs.

**Circuit breakers per agent** — If the extractor fails 5 times in 10 seconds, the pipeline stops routing to it and returns a degraded response (cached result + error flag) instead of cascading failures. I use `pybreaker` with a 30-second reset timeout.

## The Numbers That Surprised Me

| Metric | Before Pipeline | After Pipeline |
|--------|----------------|----------------|
| P99 latency | 4.2s | 680ms |
| Error rate | 12% | 0.8% |
| Cost per 1K requests | $3.40 | $0.67 |
| Debug time per incident | 45 min | 8 min |

The cost drop came from moving the classifier off GPT-4o to the fine-tuned DistilBERT. The latency drop came from parallelizing the validator checks (they're independent) and removing the LLM call from validation entirely.

## One Honest Trade-off

This architecture assumes your tasks decompose cleanly into sequential steps with defined interfaces. If your workflow needs agents to negotiate, backtrack, or share intermediate reasoning — this pipeline fights you. I tried forcing a collaborative coding workflow into this pattern. Spent two weeks fighting the framework before switching to LangGraph for that specific use case.

The sequential pipeline is a constraint, not a universal solution. Know which one you're building.

## What I'd Build Next

If I started over today, I'd add a **router agent** before the classifier — a tiny model that decides "does this need the pipeline at all?" About 23% of my traffic gets resolved by a cached response or a simple rule. Running the full pipeline on those is waste I can measure.

The router would be a 1.5B parameter model. Sub-10ms inference. Another $3/month. Pays for itself in the first 50,000 requests.
