# AI agent workflows

# Building Reliable AI Agent Workflows: A Practitioner's Guide

The first agent workflow I put into production handled support ticket triage. It read incoming messages, classified the issue, pulled relevant documentation, and drafted a reply for a human to review. It worked, but only after I stopped treating it like a single prompt and started treating it like a small program with state, branches, and retry logic.

An AI agent workflow is a sequence of LLM calls connected by tools and memory, where each step can decide what happens next. Unlike a linear chain, a workflow can loop, skip steps, or hand off to a different agent based on intermediate results. I have found this distinction to be the difference between a demo that breaks on real input and a system that runs unattended.

## The pattern I use

For most use cases, I build around four node types:

1. **Router** — Classifies the input and picks a path.
2. **Worker** — Executes a specific task using tools.
3. **Reviewer** — Checks output against constraints or sources.
4. **Orchestrator** — Manages state and decides whether to continue, loop, or finish.

A concrete example is a content research workflow I run for internal briefs. It takes a topic string as input and produces a sourced summary.

The steps are:

1. **Planner agent** breaks the topic into three to five sub-questions.
2. **Search agent** queries a search API in parallel for each sub-question, keeping the top five results per query.
3. **Synthesizer agent** reads the raw results and writes a brief under 800 words, citing URLs inline.
4. **Reviewer agent** checks the brief against the source URLs. If it finds an unsupported claim, it sends the job back to the search agent with a correction note. The loop allows a maximum of two retries before flagging for human review.

## Tools in my stack

I use the following specific tools because they separate orchestration from model logic:

- **LangGraph** for defining the state graph and conditional edges.
- **OpenAI GPT-4** for reasoning and generation.
- **Tavily** for web search and source retrieval.
- **PostgreSQL** for persistent workflow state.
- **Redis** for short-term memory between retries.

This stack is not mandatory, but the separation matters. The orchestration layer should not care which model provider you use; it should only care about state transitions and tool results.

## Example structure

Here is a simplified representation of the graph in Python:

```python
from langgraph.graph import StateGraph, END

class WorkflowState(TypedDict):
    topic: str
    sub_questions: list[str]
    search_results: list[dict]
    brief: str
    review_notes: str
    retry_count: int

def planner(state: WorkflowState):
    # LLM breaks topic into sub-questions
    return {"sub_questions": [...], "retry_count": 0}

def searcher(state: WorkflowState):
    # Parallel search calls for each sub-question
    return {"search_results": [...]}

def synthesizer(state: WorkflowState):
    # Merge results into cited brief
    return {"brief": "..."}

def reviewer(state: WorkflowState):
    # Check claims against sources
    if claims_unsupported:
        return {"review_notes": "Fix claim about X", "retry_count": state["retry_count"] + 1}
    return {"brief": state["brief"]}

def route_after_review(state: WorkflowState):
    if state["retry_count"] >= 2:
        return END
    if state["review_notes"]:
        return "searcher"
    return END

builder = StateGraph(WorkflowState)
builder.add_node("planner
