# AI agent workflows

# Building Reliable AI Agent Workflows: A Practical Blueprint

The first multi-agent workflow I deployed to handle automated content classification spiraled into an infinite loop and burned through a fifty-dollar API credit balance in less than twenty minutes. Two agents—one tasked with extraction and another with quality validation—disagreed on the formatting of a nested JSON object and politely bounced corrections back and forth until the provider cut off my API key.

That failure exposed a foundational flaw in how many developers approach agentic systems: giving language models broad autonomy over process flow almost always leads to nondeterministic behavior and runtime failure.

To build agents that run unattended in production environments, you must treat the model as an unreliable calculation engine embedded inside a deterministic state machine. Here is the operational architecture I use to keep agent workflows robust, bounded, and financially predictable.

---

## 1. The Core Pattern: Router-Worker-Evaluator

Unconstrained autonomous loops fail because context degrades over multiple turns. As context windows fill up with execution history, model attention wanders, tool definitions get confused, and hallucination rates climb.

Instead of a single agent deciding what to do next indefinitely, I decouple tasks into a three-node directed graph:

1. **The Router Node:** Takes the initial input, applies a strict categorization schema, and branches execution to a specific pipeline. The router makes no external tool calls; its only job is classification.
2. **The Worker Node:** Receives isolated input and a tightly constrained set of tools (typically one to three functions). It executes actions, formats intermediate data, and stops.
3. **The Evaluator Node:** Inspects the worker's output against a boolean validation schema. If the output passes, the graph completes. If it fails, the evaluator generates an explicit error string and sends the task back to the worker with an incremented step counter.

```
[User Input] 
      │
      ▼
┌───────────┐
│  Router   │
└─────┬─────┘
      │ (Branch selection)
      ▼
┌───────────┐
│  Worker   │◄──────────────┐
└─────┬─────┘               │
      │ (Draft output)      │ (Retry with error feedback)
      ▼                     │
┌───────────┐               │
│ Evaluator │──[Fails (<3)]─┘
└─────┬─────┘
      │ [Passes]
      ▼
 [Final Output]
```

By separating execution from validation, you avoid letting the worker evaluate its own work—a trap where models consistently rationalize their own errors.

---

## 2. Enforcing Determinism with Strict State Schemas

Every agent transition must be governed by an immutable state object. In Python, I define this state using Pydantic or a typed dictionary.

```python
from typing import TypedDict, List, Optional

class AgentWorkflowState(TypedDict):
    task_id: str
    raw_input: str
    normalized_data: Optional[dict]
    retry_count: int
    max_retries: int
    error_log: List[str]
    is_complete: bool
```

State rules must be non-negotiable:

* **Append-Only Error Logs:** Never overwrite previous errors. Workers need to see what went wrong in the prior pass to avoid repeating identical failure modes
