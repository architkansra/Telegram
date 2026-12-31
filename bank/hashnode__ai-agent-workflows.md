# AI agent workflows

# Architecting Deterministic AI Agent Workflows: From Prompt Chains to State Machines

The first time I deployed an autonomous agent loop to process unstructured vendor contracts, it burned through $140 in API credits in eighteen minutes. It got trapped in an infinite verification loop, hallucinating minor discrepancies between a line-item subtotal and tax calculation, and querying itself repeatedly to resolve a mathematical non-issue.

That failure made one reality very clear: open-ended autonomous agents are liabilities in production environments. If you want reliability, you do not let an agent decide its own stopping condition or cycle unbounded through arbitrary tools. You build a deterministic state machine where models handle narrow transformations and deterministic code handles routing, validation, and control flow.

Here is the blueprint I use to design, build, and run resilient AI agent workflows that survive production edge cases.

---

## The Core Problem: Compounding Failure Rates

Single-prompt completions can achieve 90% to 95% task accuracy if carefully prompted. However, agentic workflows inherently chain multiple steps: retrieval, planning, execution, and validation.

Basic probability dictates that if your workflow requires five sequential LLM decisions, and each decision has a 92% success rate, your end-to-end pipeline reliability drops significantly:

$$0.92^5 \approx 0.659 \text{ (65.9% success rate)}$$

A workflow that fails one out of three times is unusable for commercial software. To make these pipelines viable, you must minimize non-deterministic decision points and isolate the model's responsibility to data extraction and schema-constrained reasoning.

---

## Architectural Pattern: The Orchestrator-Worker State Machine

Instead of a monolithic agent that reads a prompt and calls tools freely, structure your system into three distinct roles:

```
[User Input] 
      │
      ▼
[1. Orchestrator / Planner] ──(Structured Plan)──► [State Store]
                                                        │
┌───────────────────────────────────────────────────────┘
▼
[2. Execution Workers] (Parallel Tool Calls / Code Sandbox)
      │
      ▼
[3. Deterministic Evaluator] ──(Pass)──► [Final Output]
      │
   (Fail)
      ▼
[Back to Orchestrator (Max 2 Retries)]
```

### 1. The Orchestrator (Planner)
The orchestrator never touches external tools directly. Its sole job is to ingest the initial state, evaluate the user request, and emit a strictly typed plan. 

I enforce this with Pydantic schemas using constrained structured outputs.

```python
from pydantic import BaseModel, Field
from typing import List, Literal

class SubTask(BaseModel):
