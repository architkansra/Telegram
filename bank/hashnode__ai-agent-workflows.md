# AI agent workflows

# How I Design AI Agent Workflows for Unattended Execution

The first agent I deployed to process support tickets spent four hours in a loop, re-reading the same email and appending duplicate tags until I killed the process. It had no iteration cap, no tool timeout, and no way to signal that it was stuck. Since then, I have rebuilt my agent workflows around one principle: the LLM makes decisions, but the system enforces boundaries.

An agent workflow is a loop where a model selects a tool, executes it, observes the result, and decides what to do next. Unlike a standard prompt chain, the path is not fixed. That flexibility is also where most production failures happen.

Here is how I build them, step by step.

## Step 1: Separate deterministic logic from probabilistic decisions

I start by drawing a hard line between what must always happen the same way and what benefits from model reasoning.

Deterministic parts:
- Input validation
- API authentication
- Database writes
- Final output formatting

Probabilistic parts:
- Choosing which tool to call
- Summarizing unstructured text
- Deciding whether a result is good enough to finish

If a step does not require reasoning, I do not put it inside the agent loop. I wrap it in a regular function and call it from the agent only when needed.

## Step 2: Choose an orchestration layer

I have used three stacks depending on the complexity:

- **LangGraph** when I need explicit state machines and conditional edges. It forces me to define the graph nodes and transitions up front, which prevents hidden loops.
- **CrewAI** when the workflow maps naturally to roles—for example, a researcher agent, a writer agent, and a reviewer agent passing a shared state.
- **OpenAI Assistants API** when I need built-in retrieval and code execution without managing my own vector database.

For most of my work, I default to LangGraph because the state is explicit and I can inspect every transition.

## Step 3: Define tools as strict functions

Every tool the agent can call gets a JSON schema with required fields and type constraints. I do not pass free-form text into a tool and hope the model parses it correctly.

Example of a tool contract I use:

```
name: create_support_ticket
parameters:
  - customer_email: string (required, email format)
  - issue_category: enum [billing, technical, access]
  - priority: enum [low, medium, high]
```

If the model omits a required field, the orchestrator returns a structured error rather than guessing. I keep the tool list small—usually between four and seven tools. More tools increase the chance of the model picking the wrong one.

## Step 4: Set hard boundaries

This is where my first deployment failed. I now enforce three limits on every agent run:

1. **Maximum iterations:** 8. If the agent has not reached a terminal state after eight tool-calling rounds, it stops and returns the best partial result.
2. **Tool timeout:** 25 seconds per call. If an external API does not respond, the workflow fails fast instead of hanging indefinitely.
3. **Token budget:** I track input and output tokens per run and abort if the estimated cost exceeds a preset threshold.

I also set temperature to 0.1 for tool-selection steps and 0.7 for drafting or summarization steps. Low temperature reduces erratic tool choices; higher temperature is reserved for creative text generation.

## Step 5: Add a reflection step

Before the agent finishes, I include a dedicated critic node. Its only job is to review the accumulated state and answer one question: is the output complete and correct based on the evidence gathered?

If the critic says no, the workflow routes back to the previous step with a specific instruction on what to fix. If the critic says yes
