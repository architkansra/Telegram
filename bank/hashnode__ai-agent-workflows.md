# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months last year debugging a document-processing pipeline that kept hallucinating invoice totals. The problem wasn't the model—it was the workflow architecture. Here's what I learned building systems that run unattended for weeks.

## The Architecture That Works

My production workflows follow a three-layer pattern:

**Layer 1: Deterministic preprocessing** — Regex, schema validation, and rule-based extraction handle 70-80% of the work. For invoice processing, I use `pdfplumber` for table extraction and a custom YAML schema that defines required fields, types, and validation rules. This runs in ~200ms per document.

**Layer 2: LLM-as-judge for edge cases** — Only documents failing schema validation (typically 15-20%) route to an LLM. I use a small model (Llama-3.1-8B or GPT-4o-mini) with a strict prompt template that outputs JSON matching my schema. Temperature 0.1, max tokens 500. Cost: ~$0.003 per document.

**Layer 3: Human-in-the-loop queue** — Anything the LLM flags as low confidence (<0.85) or that fails post-generation validation goes to a review queue. In practice, this is 2-3% of volume.

## Concrete Tools and Numbers

My current stack:
- **Orchestration**: Temporal (not LangGraph—more on that below)
- **Queue**: Redis + BullMQ for the review queue
- **Observability**: Langfuse for LLM calls, Datadog for infrastructure
- **Evaluation**: Custom pytest suite running 200 golden-set documents nightly

Latency breakdown per document (p95):
- Preprocessing: 180ms
- LLM call (when triggered): 1.2s
- Validation + persistence: 90ms
- **Total**: ~200ms for 80%, ~1.5s for the rest

Cost at 50k documents/month: ~$180 in LLM calls, ~$40 in infrastructure.

## Why Temporal Over LangGraph

LangGraph is excellent for prototyping. I used it for the first three months. But two things forced the migration:

1. **Durability**: LangGraph's checkpointing is in-memory by default. Temporal's event-sourced history means a workflow survives worker restarts, deployments, and even datacenter failures without losing state. I've had workflows resume after a 4-hour outage mid-execution.

2. **Visibility**: Temporal's Web UI shows me exactly which step failed, with input/output payloads, retry counts, and stack traces. Debugging a stuck LangGraph workflow meant adding print statements and redeploying.

The trade-off: Temporal has a steeper learning curve. Expect 2-3 weeks to become productive versus 2-3 days for LangGraph. For a team of one or two, that's a real cost.

## The Honest Limitation

**Evaluation doesn't scale linearly.** My nightly test suite catches regressions, but it only covers known failure modes. Novel document layouts—handwritten notes, rotated tables, multi-column PDFs—still slip through. I accept a 0.5% error rate on net-new formats and budget manual review time accordingly. No amount of prompt engineering has eliminated this.

## One Pattern Worth Stealing

Wrap every LLM call in a retry-with-escalation decorator:

```python
@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
def call_llm_with_fallback(prompt: str, schema: dict) -> dict:
    result = primary_model(prompt, schema)
    if result.confidence < 0.85:
        result = fallback_model(prompt, schema)  # larger model
    return result
```

This single pattern reduced my human-review queue by 40% with negligible cost increase.

---

The workflow isn't magic. It's boring engineering: validation, routing, observability, and a clear escalation path. The LLM is just one component—and not the most important one.
