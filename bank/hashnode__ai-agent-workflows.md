# AI agent workflows

# Designing Deterministic AI Agent Workflows: From Unreliable Prompts to Resilient Systems

When I deployed my first autonomous agent to production, I made the mistake of trusting a single model to act as thinker, planner, and executor all at once. The system was supposed to ingest inbound customer technical queries, query our internal Postgres documentation database, draft an answer, and submit it for peer review.

For simple queries, it looked like magic. For anything nuanced, it failed unpredictably. Sometimes it fell into infinite tool-calling loops. Other times it hallucinated SQL schema arguments, quietly caught the error, and fabricated a plausible response instead of escalating the issue. 

Reliable AI agent workflows are rarely built on purely autonomous agents roaming free inside an infinite `while` loop. They are built on finite state machines (FSMs), bounded context windows, and strict validation layers.

Here is the architectural pattern I use to build multi-step agent workflows that survive production edge cases.

---

## The Core Problem with Single-Prompt Agency

Most multi-step agent failures stem from context poisoning and compounding error rates. 

If an agent has a 90% success rate on any individual step, a five-step autonomous chain has an overall success rate of only roughly 59% ($0.90^5 \approx 0.59$). When the agent operates in a loose loop, every tool failure, unformatted JSON blob, or intermediate hallucination stays in the context window. The model then uses that polluted context to plan its next move, sending the agent into a downward spiral of degraded reasoning.

To fix this, you must separate **orchestration** from **cognition**. The LLM should decide *which* predefined branch to take, but the underlying execution framework must enforce the boundaries, parse the output, and maintain the state machine.

---

## The Architecture: Directed State Machines

Instead of letting an agent decide what to do next based on raw text history, model your workflow as a directed graph where:

1. **Nodes** represent discrete operations (either a deterministic script or a single, focused LLM task).
2. **Edges** represent deterministic conditional paths based on validated schemas.
3. **State** is an immutable, explicitly typed data structure passed from node to node.

Here is what a minimal state implementation looks like in Python using Pydantic:

```python
from typing import List, Optional, Literal
from pydantic import BaseModel, Field

class WorkflowState(BaseModel):
    query: str
    extracted_entities: List[str] = Field(default_factory=list)
    sql_query: Optional[str] = None
    query_results: Optional[List[dict]] = None
    validation_errors: List[str] = Field(default_factory=list)
    retry_count: int = 0
    next_step: Literal["extract", "query", "validate", "synthesize", "escalate", "end"]
```

By defining the state strictly, you prevent an LLM from injecting unstructured variables into downline nodes.

---

## 4 Rules for Resilient Agent Execution

### 1. Enforce Structured Outputs at Every Node
Never let an agent communicate with other components via unformatted natural language. Use structured outputs (like JSON schema validation) backed by strict type casting. 

If Node A needs to extract parameters for a database lookup, the output must adhere to an exact schema. If the LLM generates a malformed response, the execution layer intercepts it before it touches your database driver:

```python
from pydantic import ValidationError

def run_extraction_node(state: WorkflowState, model_client) -> WorkflowState:
    prompt = f"Extract search terms from: {state.query}"
    response = model_client.generate_json(prompt, schema=ExtractionSchema)
    
    try:
        validated = ExtractionSchema.model_validate_json(response
