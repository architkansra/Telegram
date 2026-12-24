# AI agent workflows

# Building AI Agent Workflows That Run Without Supervision

I spend most of my engineering time moving work out of chat windows and into repeatable loops. An AI agent workflow is not a prompt. It is a program that calls a model, inspects the output, decides whether to call another tool, and repeats until a condition is met. If you only ever chat with a model, you are not running a workflow. You are running a conversation.

Here is how I build them, the stack I use, and the one trade-off I accept every time.

## What an agent workflow actually is

I think of it as four parts:

1. **Model** – the reasoning engine. I use it to choose the next action, not to write the final answer directly.
2. **Tools** – functions the model can call: search, database queries, email sends, file writes, calculations.
3. **State** – a structured record of what has happened so far. Without state, every step starts from zero.
4. **Controller** – the loop that decides: finish now, call a tool, or stop because something went wrong.

The difference between a script and an agent workflow is that the script follows a fixed path, while the workflow lets the model decide the path within guardrails I set.

## My default stack

I keep the stack boring so I can debug it at 2 a.m.

- **Language:** Python 3.11
- **Framework:** LangGraph for state machines and conditional edges
- **Model API:** OpenAI or Anthropic, depending on which model is cheaper for the task
- **Temperature:** 0.2 for tool-selection steps, 0.7 only when I need creative synthesis
- **State store:** Postgres via Supabase, one row per workflow run
- **Retry queue:** Redis, with a maximum of 3 retries per failed tool call
- **Limits:** maximum 8 reasoning steps per run, 60-second timeout on any tool call, hard stop at $2.00 in API cost per run

## The loop I write

This is the shape of every agent workflow I deploy:

```python
from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END

class AgentState(TypedDict):
    input: str
    plan: list[str]
    step: int
    result: str | None
    error: str | None

def planner(state: AgentState):
    # Ask the model to break the goal into tool calls
    ...

def executor(state: AgentState):
    # Call the next tool in the plan
    ...

def router(state: AgentState):
    if state["error"]:
        return "retry"
    if state["step"] > 8:
        return END
    if state["result"]:
        return END
    return "executor"

workflow = StateGraph(AgentState)
workflow.add_node("planner", planner)
workflow.add_node("executor", executor)
workflow.add_edge("planner", "executor")
workflow.add_conditional_edges("executor", router)
workflow.set_entry_point("planner")
app = workflow.compile()
```

The `router` function is the most important piece. It enforces the stop conditions. Without it, the model can call tools forever, burn through tokens, and never return an answer.

## A concrete example

I recently built a workflow that takes a company domain, finds public pricing pages, extracts the pricing tiers, and writes a summary to a spreadsheet.

The steps look like this:

1. **Search** – use a search tool with the query `{domain} pricing`.
2. **Fetch** – download the top three result URLs.
3. **Extract** – ask the model to read the HTML and return a JSON list of plans and prices.
4. **
