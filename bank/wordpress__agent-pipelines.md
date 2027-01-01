# Agent pipelines

# Building Agent Pipelines That Actually Ship

I've spent the last three years wiring together LLM agents for production workloads—document extraction, code review, customer support triage, and a handful of internal tools that replaced full-time contractors. The pattern that keeps working isn't clever prompting. It's boring pipeline engineering.

## The Architecture That Survives Contact With Reality

Every pipeline I ship follows the same skeleton:

```
Input → Classifier → Router → Specialist Agents → Aggregator → Output
```

The classifier is a tiny fine-tuned BERT (distilbert-base-uncased, 66M params) that costs $0.0002 per 1K tokens and runs in 12ms on a T4. It handles intent detection and complexity scoring. Anything above 0.7 complexity gets routed to the specialist tier. Below that, a single generalist agent handles it end-to-end.

My specialist tier consists of four agents, each with a distinct system prompt, tool set, and temperature setting:

| Agent | Temperature | Tools | Typical Latency |
|-------|-------------|-------|-----------------|
| Extractor | 0.1 | PDF parser, OCR, regex library | 800ms |
| Validator | 0.0 | Schema checker, rule engine | 200ms |
| Synthesizer | 0.3 | Vector search, summarizer | 1.2s |
| Formatter | 0.0 | Jinja2 templates, Markdown cleaner | 150ms |

The aggregator is a deterministic Python function—no LLM involved. It merges outputs, handles conflicts with a precedence rule (Validator > Extractor > Synthesizer), and emits structured JSON.

## Concrete Numbers From Production

Last month this pipeline processed 847,000 documents. Cost breakdown:

- Classifier: $12.40
- Specialist agents (GPT-4o-mini): $340
- Embedding calls (text-embedding-3-small): $89
- Infrastructure (ECS Fargate, 2 vCPU/4GB, 40 concurrent): $420

Total: ~$861 for 847K documents. That's $1.02 per 1,000.

Error rate: 2.3% require human review. Most are edge cases the classifier scored 0.68–0.72—right on the boundary. I added a "shadow mode" that logs these for weekly review and retrains the classifier monthly with 500 new labeled examples.

## The Tooling Choices That Matter

**LangGraph** for orchestration. Not because it's trendy—because its checkpointing lets me resume failed runs at the exact node that crashed, and the state schema forces me to define contracts between agents explicitly.

**Pydantic v2** for every agent's input/output schema. The validation errors become my integration tests. If the Extractor emits a field the Validator doesn't expect, the pipeline fails fast at build time, not runtime.

**Redis Streams** for the queue. I tried Kafka, SQS, and RabbitMQ. Redis gives me exactly-once semantics with `XREADGROUP` + consumer groups, sub-millisecond latency, and the stream itself becomes my audit log. One `XRANGE` call reconstructs any document's full journey.

**Observability**: OpenTelemetry traces spanning every agent call, with custom attributes for `agent_name`, `token_count`, `latency_ms`, and `retry_count`. A Grafana dashboard alerts when p95 latency exceeds 3s or error rate tops 1%.

## One Honest Trade-off

The classifier adds 12ms and a moving part that drifts. Six months ago I tried removing it and routing everything to the generalist agent with a longer prompt. Cost dropped 18% (fewer specialist calls), but hallucination rate on complex documents jumped from 0.4% to 3.1%. The classifier pays for itself by keeping the expensive agents focused on what they're good at.

I re-evaluate this quarterly. If GPT-5-mini handles complexity natively, the classifier goes away. Until then, it stays.

## What I'd Build Differently Next Time

I'd invest earlier in a **replay framework**. Right now, debugging a bad output means manually reconstructing the prompt chain from logs. A replay tool that feeds a stored document through the pipeline with instrumented prompts—letting me swap agent versions, temperatures, or tools interactively—would cut incident response from 45 minutes to 5.

The pipeline works. It's boring, measurable, and makes money. That's the only metric that matters.
