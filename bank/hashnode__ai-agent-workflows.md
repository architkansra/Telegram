# AI agent workflows

# Building Reliable AI Agent Workflows That Actually Work in Production

I've spent the last two years moving AI agents from "cool demo" to "handles 500 tickets a day without me waking up at 3 AM." Here's what actually matters.

## The Architecture That Survives Contact With Reality

Most tutorials show you a single agent with a prompt and a tool loop. Production systems need something different: **explicit state machines with deterministic transitions.**

```
User Request → Classifier → Router → Specialist Agent → Validator → Response
                    ↓
              Escalation Queue (human review)
```

Every box above is a separate process with its own retry logic, timeout, and observability. The classifier is a fine-tuned DistilBERT (94% accuracy on our 12-category taxonomy). The router is a rules engine, not an LLM—LLMs drift, rules don't.

## Concrete Stack Choices

**Orchestration:** Temporal.io. Not LangGraph, not custom Celery chains. Temporal gives you durability, visibility, and replay for free. A workflow that crashes at step 4 of 7 resumes at step 4 after a deploy. That alone saved us ~40 engineering hours/month.

**State persistence:** PostgreSQL with JSONB columns for flexible schema. We tried Redis first—lost state on restart. PostgreSQL survives everything.

**Model routing:** 
- Classification: Fine-tuned DistilBERT (local, <50ms latency)
- Planning: GPT-4o-mini (cost: ~$0.15/1k tickets)
- Execution: Mix of GPT-4o and Claude 3.5 Sonnet depending on task type
- Validation: GPT-4o-mini with structured output (JSON schema enforcement)

**Tool execution:** Each tool runs in an isolated container with a 30-second timeout. We use a custom sandbox (gVisor) after a prompt injection attempt got through our first iteration.

## The Validation Layer That Catches Hallucinations

Every agent output passes through a validator before reaching the user:

```python
def validate_response(response: AgentResponse, context: TicketContext) -> ValidationResult:
    checks = [
        SchemaValidator(response.schema),           # JSON structure
        PolicyValidator(response, context.policy),  # Business rules
        FactChecker(response, context.kb),          # RAG-backed verification
        ToneValidator(response, context.brand),     # Style guide compliance
    ]
    return all(check.run() for check in checks)
```

The FactChecker uses a dedicated embedding index (text-embedding-3-small, 1536 dims) over our knowledge base. Cosine similarity threshold: 0.82. Below that, the claim gets flagged for human review.

**Numbers that matter:** This layer catches ~23% of hallucinated facts, ~12% of policy violations, and ~8% of tone issues before they reach customers.

## Human-in-the-Loop Design

We don't pretend agents handle everything. The escalation queue routes to humans when:
- Validator confidence < 0.75
- Customer explicitly requests human
- Agent loops > 3 times on same step
- PII detected in unexpected fields

Agents write **draft responses** for human review in these cases. The human clicks "approve," "edit," or "reject." Rejection feeds back into the classifier's training data (we retrain monthly with ~2,000 new labeled examples).

## Observability That Lets You Sleep

Every workflow execution emits structured logs to Datadog with these fields:
- `workflow_id`, `run_id`, `step_name`, `duration_ms`, `model_used`, `tokens_in`, `tokens_out`, `validator_passed`, `escalated`

We alert on:
- P95 latency > 8 seconds (currently 3.2s)
- Escalation rate > 15% (currently 8%)
- Validator failure rate > 5% (currently 2.1%)
- Cost per ticket > $0.50 (currently $0.18)

## One Honest Trade-off

**Latency vs. reliability.** Our median response time is 3.2 seconds. A pure LLM chain with no validation, no human loop, and no durable execution does it in ~800ms. But that version hallucinates policy details, loses state on deploys, and requires manual intervention when things break.

We chose the slower, observable, recoverable system. It costs more compute and adds latency, but it means I don't carry a pager for the agent tier anymore.

## What I'd Build Differently

If starting over, I'd invest earlier in **eval-driven development**. We spent six months shipping features before building a proper eval harness (200 golden test cases, CI gate on regression). Now every prompt change runs against the eval suite before merge. Caught three regressions last month that would have hit production.

The eval harness is just a JSONL file of inputs + expected outputs + a scoring function. Nothing fancy. But it forces clarity on what "correct" actually means for each agent type.

---

**Bottom line:** Treat agents like distributed systems, not chat interfaces. Durability, validation, observability, and human escalation paths aren't optional—they're the difference between a demo and a system you can run in production.
