# AI agent workflows

# Architecting Reliable AI Agent Workflows: Beyond Simple Prompt Chains

The first time I deployed an autonomous agent to process support tickets and sync records across our internal tools, it burned through $120 in API credits in under twenty minutes. It caught itself in an infinite semantic loop: a tool call failed due to a missing parameter, the agent asked itself what went wrong, interpreted its own error log as a user query, and generated another malformed tool call.

That failure taught me an essential rule: free-range, fully autonomous loops are a liability in production. Real-world utility comes from structured agentic workflows—systems where language models act as reasoning engines within strictly bounded, deterministic state machines.

Here is how I design, build, and debug production-grade agent workflows that actually finish their jobs without blowing up the API budget.

---

## The Core Patterns: Chains vs. Routers vs. State Loops

Most multi-step LLM implementations fall into one of three architectural patterns. Choosing the wrong one is the most common reason projects fail.

```
1. Chain:   [Input] -> [LLM Step 1] -> [LLM Step 2] -> [Output]

2. Router:  [Input] -> [Router LLM] +-> [Path A: Code Exec]
                                    +-> [Path B: DB Search]

3. State:   [State Graph] <-> [LLM Worker] <-> [Tool Validator]
                 |
                 +-> (Evaluator Check: Pass / Fail) -> [Done]
```

### 1. Sequential Chaining
The simplest architecture. The output of Prompt A becomes the input of Prompt B. 
* **Best for:** Linear tasks like extracting unstructured text from a PDF, formatting it into JSON, and then translating that JSON.
* **Failure mode:** Errors cascade silently. If Step 1 hallucinates an invoice number, Step 2 happily processes that hallucinated number.

### 2. Routing
A lightweight classification step directs the payload to a specialized worker or tool.
* **Best for:** Triage systems where queries need completely different execution paths (e.g., billing queries vs. bug reports).
* **Implementation tip:** Use small, fine-tuned models or strict schema validation for the router. The routing step should never generate natural language; it should output an enum.

### 3. Evaluator-Optimizer (State Loops)
One LLM call generates a solution or tool action, while a separate call (or a deterministic rule engine) validates the result against a set of constraints. If the check fails, feedback loops back to the generator.
* **Best for:** Code generation, data extraction with schema validation, and multi-query research tasks.
* **Safety guard:** Always hardcode a maximum iteration limit (typically 3 to 5 loops).

---

## Designing a Deterministic State Loop

When building workflows that read and write data, I avoid letting the LLM dictate control flow through free-form prompting. Instead, I manage state explicitly using a finite state machine (FSM) implemented in Python, backed by a persistent store like PostgreSQL or Redis.

Here is a simplified blueprint for an agent node that safely queries a database and validates the output using Pydantic:

```python
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any

class SQLQueryTool(BaseModel):
    query: str = Field(description="Executable read-only PostgreSQL query.")
    reasoning: str = Field(description="Why this query answers the user request.")

class AgentState(BaseModel):
    user_prompt: str
    current_step: str = "plan"
    iteration_count: int = 0
    max_iterations: int = 4
    tool_history: List[Dict[str, Any]] = []
    final_result: Optional[str] = None
    error: Optional[str] = None

def execute_agent
