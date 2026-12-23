# Agent pipelines

# How I Build Agent Pipelines That Don’t Spiral Into Chaos

An agent pipeline is not a chatbot with extra steps. It is a small production system where each unit has one job, a strict input/output contract, and a visible failure mode. The pipelines that survive are boring in the right places.

My default shape is five agents or fewer: a classifier, a retriever, a planner, an executor, and a critic. Once I cross six agents, handoffs start eating the budget and debugging turns into archaeology.

## The Contract Matters More Than the Model

Every node in my pipeline reads and writes the same state object. I define that object with Pydantic before I write any agent logic.

```python
class PipelineState(BaseModel):
    user_goal: str
    task_type: Literal["search", "write", "analyze", "refuse"]
    retrieved_docs: list[Document] = []
    plan: list[str] = []
    result: str = ""
    errors: list[str] = []
    iteration: int = 0
```

That schema does three jobs. It prevents one agent from silently inventing a field. It gives me a place to validate before the next node runs. It also makes traces readable because every handoff has the same shape.

I keep state small. If a node only needs five fields, I do not pass twenty. Long message histories are especially toxic, so I summarize or truncate to the last four relevant turns before each model call.

## The Stack I Reach For

This is not the only valid stack, but it is the one I can debug at 2 a.m.

- Python 3.11
- LangGraph for explicit state transitions and checkpointing
- Pydantic v2 for schemas and tool arguments
- Redis for short-lived working memory
- Postgres for audit logs and replayable runs
- OpenTelemetry for traces and latency
- A cheap model for classification and routing
- A stronger model only for planning and final synthesis

I avoid hidden magic. If a framework makes it hard to answer “which node produced this output?”, I replace that part with plain Python.

## Step-by-Step Build

### 1. Define the state before the agents

I write the schema, then I write tests that assert invalid states fail. If the schema is loose, the pipeline will be loose.

### 2. Make each node a pure function where possible

A node should take state, call one model or tool, and return a partial update.

```python
def retrieve(state: PipelineState) -> dict:
    docs = vector_store.search(state.user_goal, k=6)
    return {"retrieved_docs": docs}
```

Side effects live at the edges: database writes, external API calls, file changes. Those get explicit approval nodes.

### 3. Add validators between nodes

Before the executor runs, I validate that the plan is non-empty and every step is actionable. Before the critic runs, I validate that the result is not empty and cites at least one retrieved document when retrieval was used.

```python
def validate_plan(state: PipelineState) -> None:
    if not state.plan:
        raise ValueError("planner returned no steps")
    if any(len(step) < 12 for step in state.plan):
        raise ValueError("plan step too vague")
```

### 4. Put hard limits in the graph, not in hope

My defaults:

- Maximum 6 total iterations
- Maximum 5 tool calls per run
- 30-second timeout per node
- 8,000-token budget per model call
- 3 retries for transient tool failures, then fail

Infinite loops are the most common agent failure I see. A retry counter in state is not optional.

### 5. Checkpoint every node

After each node, I save state. If the process dies, I can replay from the last checkpoint instead of starting over. This also makes evaluation possible because I can inspect intermediate state.

### 6. Add observability before adding intelligence

Each node gets a trace span with:

- node name
- input token estimate
- output token estimate
- latency
- model used
- validation result

If I cannot see where time and tokens went, I cannot improve the pipeline.

## Guardrails I Do Not Skip

Tools are allowlisted. The executor cannot call any function that is not registered in a typed registry. Arguments are validated with Pydantic before execution.

Destructive actions get a separate approval node. If the plan includes deleting, sending, purchasing, or changing access, the pipeline stops and returns a structured approval request.

The critic checks for three things:

1. Did the result answer the original goal?
2
