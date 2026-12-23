# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months last year debugging a document-processing pipeline that kept hallucinating invoice totals. The problem wasn't the model—it was that I'd built a single monolithic agent trying to do everything: classify, extract, validate, and route. When it failed, I couldn't tell which step broke.

Here's what I learned building agent workflows that run in production.

## The Architecture That Works

**Separate concerns into discrete agents with explicit handoffs.**

My current stack: a classifier agent (routes to the right specialist), extraction agents (one per document type), a validator agent (checks business rules), and a router agent (sends to human review or downstream systems). Each agent has one job, one prompt, one eval set.

```
Input → Classifier → [Invoice Agent | Receipt Agent | Contract Agent] → Validator → Router → Output
```

The classifier uses a fine-tuned DeBERTa-v3-small (86M params, ~15ms latency). Extraction agents are GPT-4o-mini with structured outputs via JSON Schema. Validator is a rule engine with 47 deterministic checks—no LLM involved. Router is a simple decision tree.

## Concrete Implementation Details

**Structured outputs are non-negotiable.** Every extraction agent returns a Pydantic model:

```python
class InvoiceExtraction(BaseModel):
    vendor_name: str
    invoice_number: str
    invoice_date: date
    line_items: List[LineItem]
    subtotal: Decimal
    tax: Decimal
    total: Decimal
    confidence: float = Field(ge=0, le=1)
```

The `confidence` field lets the validator auto-approve above 0.92, flag 0.75–0.92 for review, and reject below 0.75. This threshold came from analyzing 12,000 labeled samples—my false positive rate dropped from 8% to 1.3%.

**Prompt versioning lives in git, not the database.** Each agent's prompt is a `.md` file with frontmatter:

```markdown
---
version: 3.2
model: gpt-4o-mini
temperature: 0
max_tokens: 2000
eval_set: evals/invoice_v3.jsonl
---
You are an invoice extraction specialist...
```

When I change a prompt, I run the eval set. If F1 drops, the PR gets rejected. This caught a regression where "PO number" started appearing in `invoice_number`—a subtle change that would've propagated silently.

## The Evaluation Loop

I run three eval tiers:

1. **Unit evals** (per agent, 500 cases): Run on every commit. Must pass.
2. **Integration evals** (end-to-end, 200 cases): Run nightly. Measures handoff accuracy.
3. **Shadow evals** (production traffic, 10% sample): Compare agent output vs. human corrections. Runs weekly.

The shadow eval revealed my contract agent was missing force-majeure clauses 23% of the time. Added a few-shot examples, retrained the classifier's "contract" label, fixed it.

**Cost tracking per agent:**

| Agent | Model | Avg tokens | Cost/1k docs |
|-------|-------|------------|--------------|
| Classifier | DeBERTa | N/A (local) | $0.00 |
| Invoice extract | GPT-4o-mini | 1,840 | $0.28 |
| Receipt extract | GPT-4o-mini | 920 | $0.14 |
| Contract extract | GPT-4o | 4,200 | $2.10 |
| Validator | Rule engine | N/A | $0.00 |

Contract extraction is 7.5x the cost of invoices. I'm experimenting with a fine-tuned Llama-3.1-8B for contracts—early tests show 91% of GPT-4o quality at 1/15th the cost.

## The Honest Limitation

**Multi-agent workflows add latency.** My p95 end-to-end is 4.2 seconds (classifier 15ms + extraction 1.8s + validator 5ms + router 3ms + queue overhead). For synchronous user-facing flows, that's too slow. I solve this with async processing + webhooks, but it complicates the UX. If you need sub-second responses, a single well-prompted model with function calling often beats a workflow.

## What I'd Do Differently

Start with the eval set, not the prompt. Write 100 representative cases with ground truth before touching an LLM. The eval set becomes your spec, your regression test, and your compass when prompts drift.

Also: invest in observability early. I use LangSmith for tracing, but any structured logging with `trace_id` propagation across agents lets you debug the "which agent failed" question in seconds instead of hours.
