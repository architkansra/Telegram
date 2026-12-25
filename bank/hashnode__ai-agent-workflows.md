# AI agent workflows

# Building Reliable AI Agent Workflows: A Practical Guide

I stopped treating AI agents like chatbots and started treating them like state machines. That shift saved me from debugging loops that ran for hours and cost more than the task was worth.

An agent workflow, in my practice, is a directed graph where each node is an LLM call with access to tools, and edges decide what happens next based on output. It is not a single prompt. It is not a linear chain of prompts. It is a graph with memory, decision points, and failure handling.

## The stack I use

I keep the stack boring so the agents can be complex.

- **Language:** Python
- **Framework:** LangGraph
- **Model access:** Any OpenAI-compatible API
- **State store:** SQLite during development, PostgreSQL in production
- **Task queue:** Redis for background runs
- **Observability:** Structured JSON logs written to a file, plus a simple dashboard that reads those logs

I do not use a dozen orchestration tools. More tools mean more places for state to desynchronize.

## A concrete workflow example

I will walk through a research-and-write workflow I run regularly. It has three nodes and one router.

**Node 1: Researcher**
- Input: A topic string
- Tools: Web search, page fetch
- Output: A list of sources with URLs and one-sentence summaries
- Temperature: 0.1
- Max tokens: 1500

**Node 2: Writer**
- Input: The research summary from Node 1
- Tools: None
- Output: A draft article of roughly 800 words
- Temperature: 0.7
- Max tokens: 2500

**Node 3: Reviewer**
- Input: The draft from Node 2
- Tools: None
- Output: A pass/fail decision plus a list of required changes
- Temperature: 0.2
- Max tokens: 800

**Router logic:**
- If Reviewer returns pass, the workflow ends.
- If Reviewer returns fail with fewer than three required changes, loop back to Writer with the feedback appended to the prompt.
- If Reviewer returns fail three times total, escalate to a human-in-the-loop node that writes a ticket and stops.

I set a hard limit of three revision cycles. Without it, I have watched agents rewrite the same paragraph forever while burning tokens.

## State management

State is the only source of truth. I define it as a TypedDict with these fields:

```python
class WorkflowState(TypedDict):
    topic: str
    research: list[dict]
    draft: str | None
    review: dict | None
    iteration: int
    errors: list[str]
```

Every node receives the full state and returns an update. Nodes never talk to each other directly; they talk through state. This makes it possible to pause a workflow, inspect the state in a database, and resume it later without losing context.

## Error handling that actually works

LLM calls fail. APIs time out. Parsing breaks. I wrap every node in a try-except block that does three things:

1. Catches the exception and appends it to `state["errors"]`.
2. Increments a retry counter for that specific node.
3. If the counter exceeds two, routes to an error-handling node instead of crashing the whole graph.

I also enforce timeouts. A single LLM call gets thirty seconds. If it does not return, the workflow treats it as a failure and retries or escalates. Without timeouts, a hung model can block a worker process indefinitely.

## Observability

I log every node entry and exit as a JSON line with these fields:

- `run_id`
- `node_name`
