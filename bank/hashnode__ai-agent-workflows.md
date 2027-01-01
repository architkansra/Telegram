# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months last year debugging a multi-agent system that was supposed to handle customer support triage. Three agents: one for classification, one for routing, one for drafting responses. On paper it looked clean. In production it hallucinated ticket categories, routed billing issues to the dev team, and once drafted a response promising a refund policy that didn't exist.

The problem wasn't the models. It was the workflow architecture.

## What Actually Works

After rewriting that system twice, here's the pattern I now use for every agent workflow:

### 1. Single Responsibility, Explicit Contracts

Each agent gets one job and a rigid input/output schema. No "figure it out" prompts.

```
Classifier Agent:
  Input: { ticket_text: string, customer_tier: enum }
  Output: { category: enum[BILLING|TECHNICAL|ACCOUNT|OTHER], confidence: float }
  Constraint: confidence < 0.85 → escalate to human
```

The classifier doesn't route. It doesn't draft. It classifies. That's it.

### 2. Deterministic Glue Code Between Agents

LLMs are non-deterministic. Your workflow engine shouldn't be. I use a simple Python orchestrator that handles retries, timeouts, and fallback logic—none of which live in prompts.

```python
def run_classification(ticket):
    for attempt in range(3):
        result = classifier_agent.run(ticket)
        if result.confidence >= 0.85:
            return result
        logger.warning(f"Low confidence {result.confidence}, retry {attempt + 1}")
    return EscalationRequired(ticket.id, "classifier_low_confidence")
```

Three retries. Explicit escalation. No prompt engineering can replace this.

### 3. State Machine, Not Chat History

The workflow tracks state explicitly: `NEW → CLASSIFIED → ROUTED → DRAFTED → REVIEWED → SENT`. Each transition is a function call, not a conversation turn. This means I can inspect, replay, or intervene at any stage without parsing message threads.

### 4. Human-in-the-Loop as a First-Class State

Not an afterthought. The `REVIEWED` state requires a human action before `SENT`. The dashboard shows agents' confidence scores, reasoning traces, and a one-click approve/edit/reject. Average review time: 47 seconds per ticket.

## Tools I Actually Use

| Layer | Tool | Why |
|-------|------|-----|
| Orchestration | Prefect (self-hosted) | Retries, observability, no vendor lock-in |
| Agent Framework | LangGraph | Explicit state graphs, not prompt chains |
| Evaluation | Custom pytest suite + 200 golden cases | Catches regressions before deploy |
| Monitoring | LangSmith + Grafana | Latency p99, token costs, escalation rates |

The evaluation suite runs on every PR. It catches about 12% of regressions that unit tests miss—mostly tone drift and edge-case routing errors.

## The Trade-Off

This architecture is heavier than a single prompt chain. Adding a new agent type takes ~4 hours: schema definition, orchestrator wiring, evaluation cases, dashboard updates. A prompt-only approach would take 20 minutes.

But the prompt-only version cost me three production incidents in two months. This version has had zero in eight.

## One Concrete Metric

Before the rewrite: 23% escalation rate, 4.2 minute average handle time.
After: 8% escalation rate, 1.8 minute average handle time.

The difference wasn't better prompts. It was treating the workflow like software—schemas, tests, observability, explicit failure modes—rather than a chat transcript.

---

*If you're building agent workflows, start with the state machine. Draw the boxes and arrows. Define the schemas. Write the evaluation cases first. The prompts come last.*
