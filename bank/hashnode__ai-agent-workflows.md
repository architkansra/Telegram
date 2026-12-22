# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months building agent systems that failed in production before I figured out what makes them reliable. The difference wasn't better prompts or fancier models—it was treating agents like distributed systems instead of chatbots.

## The Architecture That Works

My production agents follow a three-layer pattern:

**Orchestration layer** — A state machine (I use Temporal, but a simple Redis-backed workflow engine works) that tracks what step we're on, handles retries, and enforces timeouts. Every agent run gets a correlation ID. If something breaks at step 4 of 7, I can resume from step 4, not step 1.

**Execution layer** — Stateless workers that do one thing: call an LLM, hit an API, transform data, write to a database. No logic about "what comes next." Each worker is independently testable and replaceable.

**Observability layer** — Structured logs with the correlation ID, step name, input hash, output hash, latency, and token count. I ship these to Loki and alert on p95 latency > 30s or error rate > 2%.

## Concrete Example: Invoice Extraction Pipeline

Here's a real workflow I run weekly for a client processing 2,000+ PDFs:

```
1. ingest → download PDFs from S3, store metadata in Postgres
2. classify → route by document type (invoice, receipt, contract)
3. extract → structured JSON via GPT-4o with function calling
4. validate → Pydantic models + business rules (totals match, tax calc correct)
5. enrich → lookup vendor in ERP, attach internal IDs
6. persist → upsert to Postgres, emit Kafka event for downstream
7. notify → Slack summary with success rate, error samples
```

Each step is a separate worker. Step 3 (extract) has a 120s timeout and 3 retries with exponential backoff. Step 4 (validate) fails fast—no retries—because bad data shouldn't proceed.

## Specific Tools I Actually Use

| Layer | Tool | Why |
|-------|------|-----|
| Orchestration | Temporal (self-hosted) | Durable execution, visibility, replay |
| Queue | Redis Streams | Simple, supports consumer groups |
| LLM | GPT-4o / Claude 3.5 Sonnet | Function calling reliability |
| Validation | Pydantic v2 | Fast, composable schemas |
| Observability | Grafana + Loki + Tempo | Correlated logs, traces, metrics |
| Testing | pytest + hypothesis | Property-based tests on extractors |

## The Prompt Pattern That Survives Model Updates

I stopped writing monolithic prompts. Every LLM call uses a **system prompt + few-shot examples + schema** structure stored as versioned YAML files:

```yaml
# prompts/extract_invoice/v3.yaml
system: |
  You extract structured data from invoices. 
  Follow the JSON schema exactly. 
  If uncertain, return null for that field.
examples:
  - input: "sample_invoice_001.pdf"
    output: {"vendor": "Acme Corp", "total": 1234.56, ...}
schema: !include schemas/invoice.json
```

When a model update breaks extraction, I diff the YAML, adjust examples, bump the version, and roll out. No code changes.

## Handling the Long Tail

Agents fail on edge cases. My rule: **any step that can't reach 99.5% accuracy gets a human review queue.**

For invoice extraction, that's ~3% of documents. They land in a simple Retool app where a contractor fixes the JSON in 30 seconds. The corrected output feeds back into the few-shot examples automatically. This loop improved accuracy from 94% to 99.7% in eight weeks.

## Honest Limitation

**Debugging multi-agent interactions is still painful.** When Agent A calls Agent B which calls Agent C and something goes wrong, distributed tracing helps but doesn't eliminate the cognitive load. I've spent entire days tracing a single failure across five services. The tooling (LangSmith, Arize, custom dashboards) improves but hasn't solved this. If you're building more than 3-4 agents in a chain, budget significant time for observability and expect to build custom debugging tooling.

## What I'd Tell My Past Self

1. **Start with the orchestration layer**, not the prompts. A reliable dumb pipeline beats a fragile smart one.
2. **Version your prompts like code.** Git history on prompt changes has saved me more than once.
3. **Measure token cost per successful run**, not per API call. Retries and fallbacks multiply costs silently.
4. **Build the human review queue first.** It forces you to define "good output" concretely.
5. **Keep agents stateless and idempotent.** If you can't safely re-run step 4 seven times, your architecture is wrong.

The agents running in production today look boring. They're just workflows with LLMs as one step type. That's exactly why they work.
