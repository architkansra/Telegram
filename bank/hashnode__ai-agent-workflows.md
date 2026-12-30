# AI agent workflows

# Architecting Reliable AI Agent Workflows: State Machines, Tool Contracts, and Failure Budgets

The difference between a fragile AI demo and a production agent workflow comes down to error containment. 

When you connect a Large Language Model (LLM) to external tools—APIs, databases, and code execution sandboxes—you leave the realm of static prompt engineering and enter distributed systems engineering. Without rigid guardrails, non-deterministic model outputs turn your orchestration pipeline into an infinite loop that drains API credits and corrupts state.

I spent months debugging agents that veered off-task after the third iteration. What transformed these brittle experiments into stable systems was moving away from unbounded autonomous loops and adopting explicit, state-machine-driven agent workflows.

Here is the architectural blueprint I use to design, validate, and run reliable multi-step agent workflows.

---

## 1. The Core Paradigm: Directed Graphs over Free-Form Loops

Naive implementations often wrap an LLM in a `while` loop: the model decides whether to call a tool or finish, and the loop runs until a termination string appears. This design fails predictably in production through recursive hallucinations, repetitive tool calls, and lost context.

Reliable workflows treat agent execution as a **directed graph** where:
- **Nodes** represent discrete units of compute: an LLM generation, an API call, a data validation step, or human intervention.
- **Edges** represent state transitions determined by explicit rules rather than unconstrained text generation.

```
       [Input Request]
              │
              ▼
       [Router Node] ◄──────────────┐
              │                     │
       ┌──────┴──────┐              │
       ▼             ▼              │
  [Tool Node]   [Direct Answer]     │ (Retry / Next Step)
       │                            │
       ▼                            │
[Validator Node] ───────────────────┘
       │
  (Passes Validation)
       │
       ▼
 [Synthesizer Node]
       │
       ▼
    [Output]
```

By decoupling routing from execution, you prevent the LLM from hallucinating tools that do not exist or calling tools with malformed parameters.

---

## 2. Enforcing Tool Contracts with Strict Schemas

An agent should never receive arbitrary strings back from external tools, nor should it output raw text when a tool execution is required. Every interaction must satisfy a strictly typed contract.

I use JSON Schema and Pydantic models to enforce runtime input and output parsing. If the LLM produces a payload that violates the schema, the execution node halts before any external side effects occur.

### Example: Structuring the Tool Interface

```python
from pydantic import BaseModel, Field
from typing import Literal, Optional

class DatabaseQueryAction(BaseModel):
    action_type: Literal["sql_query"] = "sql_query"
    target_table: Literal["users", "orders", "subscriptions"]
    query_filter: str = Field(..., description="A safe, parameterized WHERE clause")
    limit: int = Field(default=10, le=50)

class FinalAnswerAction(BaseModel):
    action_type: Literal["final_answer"] = "final_answer"
    summary: str
    confidence_score: float = Field(..., ge=0.0, le=1.0)
```

By constraining the `action_type` to a discriminated union, you force the model into a structured decision fork. The parsing layer rejects payloads containing unauthorized tables or limits exceeding 50 records before the database client ever sees them.

---

## 3. The Three Non-Negotiable Circuit Breakers

Autonomous agents fail when they enter non-convergent execution paths. To prevent runaways, every workflow I run
