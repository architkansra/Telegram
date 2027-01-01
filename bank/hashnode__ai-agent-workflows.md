# AI agent workflows

# Building Reliable AI Agent Workflows: What Actually Works in Production

I've spent the last two years moving AI agents from impressive demos to systems that handle real customer traffic. The gap is wider than most people expect. Here's what I've learned works—and what doesn't.

## The Core Problem: Agents Are Unreliable by Default

A single LLM call fails maybe 2-5% of the time. Chain five calls together and you're looking at 20%+ failure rates. Add tool use, and you get hallucinated function parameters, infinite loops, and agents that confidently lie about what they did.

My first production agent was a customer support triage system. It looked great in testing. In production, it hallucinated ticket categories, called the wrong APIs, and once told a customer their refund was processed when it hadn't been. That incident taught me to design for failure from day one.

## Architecture That Survives Contact with Reality

### 1. Explicit State Machines, Not Implicit Chains

Don't string prompts together and hope. Define states explicitly:

```
States: INTAKE → CLASSIFY → ENRICH → ROUTE → RESOLVE → CLOSE
Transitions: Each has success/failure/escalation paths
```

I use a simple JSON schema for this. Each state has:
- Required inputs (validated before entry)
- Expected outputs (validated before exit)
- Max retries (usually 2)
- Fallback behavior (escalate to human, queue for review, return error)

This alone eliminated 80% of the "agent went rogue" incidents.

### 2. Tool Calling with Strict Schemas

Every tool gets a JSON Schema with `additionalProperties: false`. No exceptions. If the model tries to pass extra fields, the call fails and we retry with a correction prompt.

```json
{
  "name": "create_ticket",
  "parameters": {
    "type": "object",
    "properties": {
      "category": {"type": "string", "enum": ["billing", "technical", "account"]},
      "priority": {"type": "integer", "minimum": 1, "maximum": 4},
      "summary": {"type": "string", "maxLength": 200}
    },
    "required": ["category", "priority", "summary"],
    "additionalProperties": false
  }
}
```

### 3. Observability Built In, Not Bolted On

Every agent run logs:
- State transitions with timestamps
- Token usage per step
- Tool calls with inputs/outputs
- Retry counts
- Final outcome

I store this in ClickHouse. Queries like "show me all runs that retried CLASSIFY more than once" or "what's the p95 latency for ENRICH" are trivial. Without this, you're debugging blind.

## Concrete Patterns That Work

### The Validator-Refiner Loop

For any output that matters, use a second, cheaper model to validate:

```
Primary model (GPT-4o) → generates response
Validator model (GPT-4o-mini) → checks against criteria
If fail → feedback to primary → retry (max 2)
```

Criteria examples:
- "Does the response cite only provided context?"
- "Are all required fields present?"
- "Is the tone appropriate for a billing dispute?"

Cost: ~$0.002 per validation. Worth every penny.

### Human-in-the-Loop as a First-Class State

Don't treat escalation as failure. Design it as a normal state:

```
ESCALATE_WAIT → (human acts) → RESUME_FROM_CHECKPOINT
```

The agent checkpoints its full context before escalating. When the human resolves it, the agent picks up exactly where it left off. This requires serializing the entire conversation state—tools called, outputs received, intermediate reasoning. I use msgpack for this; it's compact and fast.

### Deterministic Preprocessing

Anything that can be deterministic should be. Regex, string matching, database lookups—do these *before* the agent sees the input.

Example: Order number extraction. A regex catches 95% of formats. The agent only handles the weird edge cases. This reduces token usage and eliminates a whole class of hallucinations.

## Tools I Actually Use

| Purpose | Tool | Why |
|---------|------|-----|
| Orchestration | Temporal | Durable execution, built-in retries, visibility |
| Validation | Pydantic + custom validators | Schema enforcement at runtime |
| Observability | ClickHouse + Grafana | Fast analytical queries on millions of runs |
| Evaluation | Braintrust | Regression testing on real production traces |
| Prompt versioning | Git (plain text files) | Diffs, history, code review |

I've tried LangChain, LlamaIndex, AutoGen, CrewAI. They add abstraction layers that make debugging harder. Temporal + raw API calls + explicit state machines gives me control without the magic.

## Evaluation: The Part Everyone Skips

You need three evaluation layers:

**1. Unit tests for tools** — Fast, deterministic, run on every PR.
```python
def test_create_ticket_validates_priority():
    with pytest.raises(ValidationError):
        create_ticket(category="billing", priority=5, summary="test")
```

**2. Golden set evaluation** — 200-500 real production traces (anonymized). Run nightly. Compare new prompt/model against previous version. Metrics: task success rate, tool call accuracy, hallucination rate.

**3. Canary deployment** — Route 5% of traffic to new version. Alert if error rate > 2x baseline or latency > 2x baseline. Auto-rollback on failure.

Without the golden set, you're guessing. With it, I caught a regression where GPT-4o-mini started dropping required fields in tool calls—something unit tests missed because the schema was valid, just incomplete.

## The Honest Limitation

**Agents still can't reliably handle multi-step reasoning with branching logic across more than 3-4 steps.** 

I've tried every prompting technique: chain-of-thought, tree-of-thought, reflexion, ReAct, plan-and-execute. They work for demos. In production, the model loses track of context, contradicts earlier steps, or gets stuck in loops. 

My workaround: decompose complex workflows into multiple single-purpose agents with explicit handoffs. Each agent does one thing well. The orchestrator (deterministic code) manages flow. This works—but it means you're building software engineering, not "agentic AI." The industry marketing implies autonomy; the reality is careful engineering.

## What I'd Tell My Past Self

1. **Start with the failure modes.** List every way the agent can fail. Design mitigations before writing a single prompt.

2. **Invest in the golden set early.** 50 real traces beat 10,000 synthetic ones.

3. **Use the cheapest model that works for each step.** Classification? GPT-4o-mini. Complex reasoning? GPT-4o. Validation? GPT-4o-mini. This cuts costs 10x vs using the biggest model everywhere.

4. **Treat prompts as code.** Version them. Review
