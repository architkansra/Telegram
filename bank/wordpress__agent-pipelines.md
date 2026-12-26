# Agent pipelines

# Building Agent Pipelines That Don't Break in Production

I spent months trying to make a single, massive prompt handle multi-step research and data enrichment. The system prompt was over 1,800 tokens of rules, negative constraints, and output formatting demands. It worked roughly 70% of the time. The other 30% of the time, the model hallucinated citations, dropped half the requested JSON fields, or ignored validation criteria entirely.

The fix was not switching to a larger model or endlessly tweaking adjectives in the prompt. The fix was tearing the monolith apart and assembling an agent pipeline.

An agent pipeline treats language models like UNIX utilities: small, specialized units connected by strict data contracts. Instead of asking one model instance to think, fetch, filter, write, and verify simultaneously, you break the workflow into distinct stages where each agent does exactly one job before passing structured state to the next.

Here is how to design, build, and debug deterministic pipelines that can run millions of executions without falling apart.

---

## The Core Pattern: Linear Chaining vs. Directed Graphs

Most automation tasks fall into one of two topological structures: linear chains or directed cyclical graphs.

```
Linear Chain:
[Ingest] -> [Parse / Schema] -> [Enrich / Tool Call] -> [Validate] -> [Output]

Cyclical Graph (Evaluator-Optimizer):
[Draft Generation] -> [Reviewer Agent]
       ^                     |
       |--- (If Failed) -----|
                             v (If Passed)
                       [Final Sink]
```

A **linear chain** works when dependencies are strictly sequential. For instance, parsing an incoming invoice, matching line items against a database, and posting the ledger entry.

A **cyclical graph** introduces feedback loops. An agent drafts an output, a second agent runs deterministic tests against it (like schema checks, linting, or factual boundary conditions), and if the check fails, the pipeline feeds the error message back to the generator for another pass.

For 80% of backend tasks, you should stick to linear chains. Loops introduce non-deterministic runtimes and can spiral into infinite token-burning traps if exit conditions are loose.

---

## The Four Stages of an Industrial-Grade Pipeline

In my production builds, I rely on a four-tier architecture implemented in Python, using Pydantic for validation and LiteLLM or native SDKs for model routing.

### 1. The Normalizer (Extraction & Typing)
Raw inputs are messy. Users submit broken markdown, customer service tickets contain garbled phone numbers, and web scrapers dump arbitrary HTML. 

The first agent's sole purpose is taking arbitrary unstructured text and coercing it into a strictly typed Pydantic object.

```python
from pydantic import BaseModel, Field

class ExtractedLead(BaseModel):
    company_name: str
    contact_email: str | None = None
    employee_count_estimate: int = Field(default=1, ge=1)
    primary_pain_point: str
```

If the model fails to populate these fields according to the schema, the pipeline throws an immediate schema validation error right at the gate, before expensive downstream logic runs.

### 2. The Router (Conditional Branching)
Never force every request through every tool. A routing agent reads the structured state from Stage 1 and tags the payload with an execution route.

Instead of writing a prompt asking "What should we do?", you constrain the output to an enum:

```python
from enum import Enum

class PipelineRoute(str, Enum):
    DATABASE_QUERY = "database_query"
    EXTERNAL_API_LOOKUP = "external_api_lookup"
    HUMAN_ESCALATION = "human_escalation"
    TERMINATE = "terminate"
```

A simple Python `match` statement then routes the payload. No agent decides its own code execution paths; Python handles control flow, not the language model.

### 3. The Execution Worker (Tool Execution)
This is where external operations occur. The model is given a strict JSON tool schema to generate API parameters, but the model *never executes the network call itself*. 

1. Agent outputs: `{"tool": "fetch_user_history", "account_id": "usr_8821"}`
2. Python intercepts the JSON, runs the internal function, queries the database, and injects the raw result back into the pipeline context.
3. Keep the agent blind to the network layer to eliminate arbitrary network exploits and maintain standard connection pooling.

### 4. The Validator / Guardrail
The most common mistake in pipeline design is trusting the generation agent's self-evaluation. 

If Agent A writes an analytical summary, Agent A will almost always claim its summary is accurate. Instead, pass the generated output along with the original source document to a distinct, colder agent (temperature 0.0) with an adversarial prompt:

> *"Locate any factual claim in the provided summary that cannot be explicitly cross-referenced with the source text. If any unsupported statement exists, return pass=False and quote the violation."*

---

## State Management and Checkpoints

State is the shared memory passed along the pipeline. Rather than keeping a messy rolling conversation transcript, maintain an explicit state dictionary.

```python
from typing import TypedDict, List, Dict, Any

class PipelineState(TypedDict):
    input_text: str
    normalized_data: Dict[str, Any]
    route_selected: str
    tool_outputs: List[Dict[str, Any]]
    final_output: str
    error_log: List[str]
    iteration_count: int
```

Store this dictionary in an external datastore (like Redis or PostgreSQL) after every stage completes. 

Why? Because networks drop connections, APIs hit rate limits, and cloud nodes cycle. If your pipeline fails at
