# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months last year debugging a customer support agent that kept hallucinating refund policies. The breaking point came when it offered a customer a 200% refund on a $12 subscription. That mistake cost me a weekend and taught me more about agent architecture than any tutorial.

Here's what I've learned building workflows that survive contact with real users.

## The Architecture That Works

My production agents run on a three-layer pattern:

**Layer 1: Router** — A small classifier (DistilBERT, 66M parameters) routes incoming requests to specialized sub-agents. Cost: ~$0.0002 per request. Latency: 12ms p95.

**Layer 2: Specialists** — Each handles one domain: billing, technical, account, cancellations. They're prompted with 15-20 few-shot examples and a strict JSON schema. No chain-of-thought — it adds latency and failure modes.

**Layer 3: Validator** — Every response passes through a rule engine before reaching the user. Hard-coded checks: refund amounts ≤ 100%, no policy contradictions, required fields present. This catches the 3-4% of responses that slip past prompting.

## Concrete Tools and Numbers

**Framework**: LangGraph (not LangChain — the graph-based state machine handles loops and retries cleanly). State persists to PostgreSQL with a 30-day TTL.

**Models**: 
- Router: fine-tuned DistilBERT on 12K labeled tickets
- Specialists: GPT-4o-mini at temperature 0.1
- Validator: deterministic Python rules + a single GPT-4o call for "does this answer the user's actual question?"

**Observability**: Every turn logs to ClickHouse — input, route, specialist response, validator decision, final output. I query this weekly to find systematic failures.

**Cost**: ~$0.018 per resolved conversation (median 4.2 turns). The validator adds $0.003 but prevents escalations that cost $12+ in human time.

## The Workflow Pattern

```
User message → Router → Specialist → Validator → (retry Specialist | escalate | respond)
```

Key detail: the validator can trigger *one* retry with a correction hint. Example: "Response mentions 'pro-rated refund' but policy only allows full refunds within 14 days. Regenerate without pro-rated language."

This single retry loop resolves 67% of validator failures. The rest escalate to humans with full context.

## A Real Failure Mode

The router misclassifies "cancel my subscription" as "billing inquiry" 8% of the time because users say "I want to cancel my billing." The billing specialist then explains payment methods instead of cancelling.

My fix: a pre-router keyword gate that catches "cancel," "terminate," "stop," "end" and forces the cancellation specialist. It's inelegant. It works.

## Honest Limitation

**Context window pressure.** As I add specialists (now at 12), the router's few-shot examples grow. At 200 examples, classification accuracy plateaus but latency hits 45ms. I'm experimenting with a two-stage router — coarse category first, then fine-grained — but it adds complexity. There's no clean solution yet; every approach trades off latency, accuracy, or maintainability.

## What I'd Build Next Time

1. **Eval harness first**. Before a single prompt, define 200 golden test cases per specialist. Run them on every change.
2. **Structured output from day one**. JSON schema validation in the validator, not post-hoc parsing.
3. **Human-in-the-loop UI** for the 3% escalation path — agents that can't hand off cleanly create shadow work.

The agent that doesn't hallucinate refund policies? It's the one with a validator that knows the policy better than the LLM does.---
*Published as an emergency backup. No dates, no news, no trends — just the architecture that survived production.*
