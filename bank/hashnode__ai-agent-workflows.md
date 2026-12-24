# AI agent workflows

# Building Reliable AI Agent Workflows

I built my first agent workflow after watching a single LLM call fail at a three-step task. The model could write a plan, but it could not execute the plan, read the tool output, notice an error, and adjust. That gap is what an agent workflow closes.

An agent workflow is an LLM wrapped in a loop. It has access to external tools, a place to store state, and a controller that decides when to call a tool, when to ask the model again, and when to stop.

## The loop I use

Every workflow I build follows the same four-step cycle:

1. **Plan**: The model proposes the next action and selects a tool.
2. **Act**: The system executes the tool and captures the raw result.
3. **Observe**: The result is injected back into the prompt as context.
4. **Reflect**: The model decides whether the goal is met or whether another iteration is needed.

If the model requests a tool that does not exist, or if a tool returns an error, the loop catches it and feeds the error message back so the model can retry with corrected arguments.

## A concrete example

I once built a document research agent with these tools:

- `search_kb(query)` — semantic search over an internal knowledge base
- `read_chunk(doc_id, offset)` — fetch a specific text segment
- `summarize(text)` — condense long passages

Given the question "What are the refund policy exceptions for enterprise customers?", the workflow did this:

1. The model called `search_kb("enterprise refund policy exceptions")`.
2. The search returned three document IDs.
3. The model called `read_chunk` on the most relevant document.
4. The chunk mentioned a 90-day window but excluded custom contracts.
5. The model called `read_chunk` on a second document about contract overrides.
6
