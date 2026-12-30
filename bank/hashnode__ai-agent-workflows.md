# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months last year debugging a document-processing pipeline that kept hallucinating invoice totals. The problem wasn't the model—it was the workflow architecture. Here's what I learned building agent systems that survive production.

## The Architecture That Works

My current stack: a supervisor agent that routes to three specialists (extraction, validation, enrichment), each with its own prompt template, tool set, and retry logic. The supervisor doesn't reason—it routes. That distinction matters.

```
User Request → Supervisor (router) → Specialist → Validator → Response
                    ↓
              Fallback Handler
```

**Concrete numbers:** 94% first-pass accuracy on 12,000 monthly documents. The 6% that fail route to a human review queue with full context preserved.

## Specialist Design Patterns

### Extraction Agent
- **Model:** GPT-4o-mini (cost: ~$0.15/1K docs vs $2.50 for 4o)
- **Tools:** PDF parser, OCR fallback, table extractor
- **Prompt constraint:** "Return JSON only. No explanations. Missing fields = null."
- **Temperature:** 0.1

### Validation Agent
- **Model:** Same model, different system prompt
- **Tools:** Regex patterns, business rule engine, database lookups
- **Job:** Cross-field consistency (invoice date ≤ due date, line items sum to total)
- **Output:** PASS/FAIL with specific failure codes

### Enrichment Agent
- **Model:** Smaller fine-tuned model (Llama-3.1-8B on our domain data)
- **Tools:** Vendor database, tax code API, currency conversion
- **Latency budget:** 800ms p95

## The Retry Logic That Prevents Cascading Failures

Each specialist gets two retries with exponential backoff (1s, 3s). On third failure, the supervisor logs the full trace—input, intermediate outputs, error—and escalates to the dead-letter queue. No silent failures.

```python
# Simplified supervisor routing
async def route(request):
    for attempt in range(3):
        result = await specialist.run(request)
        if validator.check(result):
            return enrich(result)
        request = add_context(request, result, validator.errors)
    return escalate(request)
```

## Tool Calling: Structured Outputs or Bust

I learned this the hard way. Early versions used free-text tool calls. The model would invent parameters. Now every tool has a strict JSON schema with `additionalProperties: false`. The extraction agent calls `extract_invoice_fields` with exactly these parameters:

```json
{
  "file_base64": "string",
  "page_range": "[int, int]",
  "required_fields": ["vendor", "total", "date", "line_items"]
}
```

Validation fails fast if the schema doesn't match. No parsing gymnastics.

## Memory Management

Agents don't share memory. They share context through the supervisor. Each specialist receives only what it needs: the extraction agent gets the raw document; validation gets extracted fields plus business rules; enrichment gets validated data plus vendor ID.

This prevents context pollution. The enrichment agent never sees OCR artifacts. The validator never sees the raw PDF.

## Cost Control in Production

| Component | Monthly Volume | Cost/Unit | Monthly Cost |
|-----------|---------------|-----------|--------------|
| Extraction | 12,000 | $0.0018 | $21.60 |
| Validation | 12,000 | $0.0009 | $10.80 |
| Enrichment | 11,280 (94%) | $0.0004 | $4.51 |
| Human Review | 720 (6%) | $3.50 | $2,520.00 |
| **Total** | | | **$2,556.91** |

Human review dominates cost. Every 1% accuracy improvement saves ~$250/month. That's the optimization target.

## The Honest Limitation

**This architecture breaks down with long-context reasoning tasks.** If a document requires synthesizing information across 50 pages to answer one question, the specialist model loses the thread. The supervisor can't route what it doesn't understand.

For those cases, I fall back to a single long-context model (Gemini 1.5 Pro, 1M tokens) with a carefully crafted prompt. It costs 10x more per document but handles the 2% of cases the pipeline can't. The routing logic:

```python
if document.page_count > 20 or requires_cross_page_reasoning(document):
    return long_context_agent.process(document)
```

## What I'd Build Differently

1. **Observability first.** I added structured logging three months in. Should have been day one. Every agent emission now includes: `agent_id`, `trace_id`, `latency_ms`, `token_count`, `decision`.

2. **Eval harness before production.** We run 500 golden-set documents nightly. Catches prompt regressions before users do.

3. **Explicit versioning.** Each specialist prompt is versioned (v1.3, v1.4). Rollback is a config change, not a code deploy.

## The Mental Model

Don't build "an AI agent." Build a **pipeline of specialized, auditable, replaceable components** where an LLM happens to be the processing engine for certain stages. The LLM is interchangeable. The pipeline contract—inputs, outputs, SLAs, failure modes—is not.

That's the difference between a demo and a system that runs unattended at 2 AM.
