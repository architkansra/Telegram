# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months last year debugging a document-processing pipeline that kept hallucinating invoice totals. The fix wasn't a better model—it was adding a deterministic validation step that caught 94% of errors before they reached the database. That lesson reshaped how I design every agent workflow since.

## The Architecture That Works

My production workflows follow a three-layer pattern:

**Layer 1: Deterministic Guards**
Every agent starts with regex, schema validation, and rule-based filters. A document classifier routes PDFs to the right extractor before any LLM sees them. This cuts token costs by roughly 60% and eliminates entire categories of hallucination.

**Layer 2: Specialized Agents**
Each agent does one thing well:
- `extractor` pulls structured data with function calling
- `validator` runs business logic checks (totals match line items, dates are chronological)
- `enricher` adds external data (vendor lookup, currency conversion)
- `formatter` outputs canonical JSON for downstream systems

**Layer 3: Orchestration with Explicit State**
I use a simple state machine: `pending → extracting → validating → enriching → complete | failed`. Each transition logs input/output to Postgres. When something breaks, I replay from the last good state instead of re-running the whole pipeline.

## Concrete Stack

| Component | Tool | Why |
|-----------|------|-----|
| Orchestration | Temporal | Durable execution, built-in retries, visibility |
| Agent Framework | Instructor + Pydantic | Structured outputs, validation at the boundary |
| Models | GPT-4o for extraction, Haiku for classification | Cost/quality trade-off per task |
| Observability | Langfuse + custom dashboards | Token costs, latency, error rates per agent |
| Queue | Redis + BullMQ | Priority jobs, dead-letter handling |

## A Real Pipeline: Invoice Ingestion

```
PDF → classify → extract → validate → enrich → store → notify
```

**Classify** (Haiku, ~$0.0002/page): Routes to `us_invoice`, `eu_invoice`, `receipt`, or `reject`.

**Extract** (GPT-4o, function calling): Returns `Invoice{line_items: LineItem[], totals: Totals, vendor: Vendor}`. Pydantic model enforces types—no optional fields unless truly optional.

**Validate** (deterministic): 
```python
def validate(invoice: Invoice) -> ValidationResult:
    errors = []
    if sum(item.amount for item in invoice.line_items) != invoice.totals.subtotal:
        errors.append("Line items don't sum to subtotal")
    if invoice.totals.subtotal + invoice.totals.tax != invoice.totals.total:
        errors.append("Tax calculation mismatch")
    if invoice.date > date.today():
        errors.append("Future date")
    return ValidationResult(errors=errors)
```

**Enrich** (cached lookups): Vendor normalization via internal API, exchange rates from ECB daily feed (cached 24h).

**Store**: Upsert to Postgres with idempotency key (hash of PDF content).

**Notify**: Slack webhook for failures, email summary for successes.

## Numbers That Matter

- **Cost per invoice**: $0.018 median (range $0.008–$0.045)
- **End-to-end latency**: 12s p50, 45s p99
- **Human review rate**: 3.2% (mostly rejected classifications)
- **Hallucination rate after validation**: <0.1% (measured via quarterly audit of 500 samples)

## The Honest Trade-off

This architecture adds latency. A single LLM call with a massive prompt would be faster end-to-end—but it would also be opaque, untestable, and expensive to debug. I accept 12 seconds of latency to get:
- Replayability without re-running LLMs
- Per-agent cost tracking
- Deterministic validation that catches what models miss
- Ability to swap models per agent without rewriting the pipeline

## What I'd Change

The validation layer is still too custom. Every new document type needs new validation rules written in Python. I'm experimenting with a rules engine (probably JSONLogic) so domain experts can update checks without code deploys. Not there yet.

---

**Start small**: Pick one document type. Build the classify → extract → validate loop. Add observability before you add a second agent. The orchestration framework matters less than the discipline of keeping agents small, typed, and auditable.
