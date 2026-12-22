# AI agent workflows

# Building Reliable AI Agent Workflows That Actually Ship

I spent six months last year debugging a document-processing pipeline that kept hallucinating invoice totals. The fix wasn't a better prompt—it was restructuring how the agents talked to each other. Here's what I learned building workflows that survive contact with production data.

## The Architecture That Worked

Three agents. One orchestrator. No circular dependencies.

```
Orchestrator → Classifier → Extractor → Validator → Storage
```

Each agent has a single responsibility and a strict contract. The classifier returns `{"document_type": "invoice", "confidence": 0.94}`. The extractor receives that payload and returns structured fields. The validator runs deterministic checks—regex on invoice numbers, date parsing, arithmetic on line items. If validation fails, the orchestrator routes to a human review queue with the exact failure reason.

No agent calls another agent directly. The orchestrator handles all routing, retries, and dead-letter logic.

## Concrete Tool Choices

**Orchestration:** Temporal. Not LangGraph, not AutoGen. Temporal gives me durable execution, built-in retries with exponential backoff, and visibility into every workflow execution. I can replay a failed run from step three without re-running the expensive OCR step.

**Agent framework:** Instructor + Pydantic for structured outputs. Every agent returns a validated model. If the LLM drifts, the validation error surfaces immediately rather than corrupting downstream state.

**Model routing:** 
- Classifier: `gpt-4o-mini` (cost: ~$0.0003 per document)
- Extractor: `gpt-4o` (cost: ~$0.008 per document)  
- Validator: Zero LLM calls. Pure Python.

**Observability:** Langfuse for tracing, but I export spans to Datadog for alerting. Cost per 10k documents: ~$45 in LLM calls, ~$12 in Temporal Cloud.

## The Retry Strategy That Prevented Cascade Failures

First attempt: exponential backoff starting at 2 seconds, max 3 retries.

Problem: Transient API errors on the extractor would retry, succeed, but the classifier had already timed out waiting. The orchestrator marked the whole workflow failed.

Fix: Separate retry policies per agent. Classifier gets 1 retry (it's cheap). Extractor gets 5 retries with 30-second max backoff. Validator gets 0 retries—it's deterministic.

```python
# Temporal activity options per agent
classifier_options = ActivityOptions(
    retry_policy=RetryPolicy(maximum_attempts=2, initial_interval=2)
)
extractor_options = ActivityOptions(
    retry_policy=RetryPolicy(maximum_attempts=6, initial_interval=5, maximum_interval=30)
)
validator_options = ActivityOptions(
    retry_policy=RetryPolicy(maximum_attempts=1)
)
```

## Handling the Long Tail

Ten percent of documents break the extractor. Handwritten totals, scanned receipts with coffee stains, multi-page invoices where the total lives on page three.

I added a `requires_human_review` boolean to the extractor output. When true, the orchestrator writes the raw OCR text, the partial extraction, and the confidence scores to a Postgres queue. A simple internal tool lets reviewers correct fields and click "Approve"—which re-enters the workflow at the validator step.

This handles the long tail without complicating the happy path.

## One Honest Trade-off

**Latency.** A document takes 8–12 seconds end-to-end. The orchestrator overhead is ~200ms. The extractor call is 6–9 seconds. For batch processing this is fine. For a user waiting on an upload screen, it feels slow.

I've experimented with streaming the extractor output field-by-field to show progressive results, but the validator needs the complete structure to run arithmetic checks. The architecture prioritizes correctness over perceived speed. If you need sub-second responses, this pattern won't work—you'd need a fundamentally different approach with speculative execution or cached predictions.

## What I'd Do Differently

I'd invest earlier in a proper evaluation harness. We ran 2,000 documents through manual review before automating the validator thresholds. A synthetic test suite with known-good extractions would have caught the "invoice date vs due date" confusion two weeks sooner.

Start with 50 hand-labeled examples. Build the eval before you build the second agent.
