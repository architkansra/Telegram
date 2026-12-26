# AI agent workflows

# How I Design Multi-Agent Workflows That Don't Crash in Production

Single-call prompts break down the moment an application requires multi-step reasoning, external data retrieval, and deterministic validation. When I started moving from raw prompts to agentic systems, my initial builds were brittle: agents got stuck in infinite reflection loops, token bills exploded, and outputs drifted into hallucinated garbage after three consecutive tool calls.

To run agents reliably, you must stop treating them like chatbots and start treating them like state machines with probabilistic execution units. Here is the operational framework and architecture I use to build robust, production-grade agent workflows.

---

## 1. The Core Architecture: Graph-Based State Machines

The most reliable pattern for agent workflows is not an open-ended autonomous loop where an agent decides everything it wants to do until it feels like stopping. That approach is unpredictable. 

Instead, I organize tasks into a cyclic directed graph where:
1. Every node represents a specific function (an LLM generation step, a deterministic API call, or a database query).
2. Every edge represents a conditional transition based on strictly validated outputs.
3. A centralized state object flows between nodes, retaining history, tool outputs, and execution metadata.

### The Central State Object

The state must be strictly typed. I use Pydantic schemas to validate data before it passes to the next node:

```python
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field

class WorkflowState(BaseModel):
    task_id: str
    original_input: str
    plan: List[str] = Field(default_factory=list)
    current_step: int = 0
    extracted_data: Dict[str, Any] = Field(default_factory=dict)
    validation_errors: List[str] = Field(default_factory=list)
    retry_count: int = 0
    final_output: Optional[str] = None
```

If a node produces output that violates the schema, the runtime intercepts the error before any downstream model sees it. This prevents downstream context contamination.

---

## 2. Decoupling Planning from Execution

Giving a single agent prompt both the authority to plan, execute tools, and review its own output invites compounding errors. I split these responsibilities into distinct phases:

### Phase A: The Planner
The planner receives the user prompt and returns a fixed array of subtasks matching a strict JSON schema. It does not call external tools. Its only job is decomposition.

### Phase B: The Worker
The worker executes one subtask at a time. It receives only the data relevant to that step, keeping the context window lean. If a subtask requires querying an external SQL database or calling a REST API, the worker
