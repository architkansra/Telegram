# AI agent workflows

# Building Reliable AI Agent Workflows: A Pattern That Actually Scales

I stopped treating LLMs as chatbots and started treating them as workers on an assembly line. That shift changed everything about how I automate repetitive work. Instead of asking a model to answer a question in one shot, I build workflows where the model decides what to do next, calls tools, reads the results, and corrects itself before producing a final answer.

Here is the pattern I use, the concrete steps I follow, and the one trade-off I cannot ignore.

## What I mean by an agent workflow

An agent workflow is a loop, not a line. The model receives a goal, selects a tool from a defined set, executes it, observes the output, and then decides whether the task is complete or whether another step is needed. The model does not just generate text; it orchestrates actions.

I use three components in every workflow:

1. **A planner** that breaks a goal into ordered sub-tasks.
2. **A tool executor** that runs API calls, database queries, or code snippets.
3. **A reflector** that checks the output against success criteria and triggers a retry if needed.

## The pattern I follow

I design workflows around a four-step loop: Plan, Act, Observe, Revise.

### Step 1: Plan
The model receives the user goal and writes a JSON plan. Each step in the plan names a tool and the arguments it needs. I constrain the output with a strict JSON schema so downstream code can parse it without guessing.

Example plan structure:
```json
{
  "steps": [
    {"tool": "web_search", "args": {"query": "..."}},
    {"tool": "summarize", "args": {"source": "step_1_output"}},
    {"tool": "validate", "args": {"criteria": "..."}}
  ]
}
```

I set the planner temperature to 0.2. Low randomness here means the plan is stable and repeatable.

### Step 2: Act
A separate execution layer reads the plan and calls the tools one at a time. I never let the model call tools directly in the same completion that generates the final answer. Separating planning from execution prevents the model from hallucinating tool results.

Each tool call gets a maximum of three retries with exponential backoff. If a tool fails three times, the workflow halts and returns a structured error instead of spiraling.

### Step 3: Observe
After every tool call, I store the raw output in a short-term memory buffer. The buffer holds the last five tool results. I keep the window small because feeding an entire conversation history into every step increases cost and noise without improving decisions.

### Step 4: Revise
A reflector model reads the latest observation and answers one question: Is the goal satisfied? If yes, the workflow moves to final synthesis. If no, it writes a corrected plan and the loop repeats.

I cap the total loop at five iterations. Without a hard cap, an agent can chase its own tail indefinitely, burning tokens and time on marginal improvements.

## A concrete workflow I run in production

I use this pattern for research brief generation. The goal is: "Produce a one-page summary of competing products in a market category."

The workflow looks like this:

1. **Parse** the market category into three search queries (competitors, pricing, key features).
2. **Search** for each query in parallel.
3. **Extract** the top three results per query using a reader API.
4. **Summarize** each result into bullet points.
5. **Cross-check** the bullet points for contradictions (for example, two sources listing different founding years).
6. If a contradiction exists, run one additional targeted search to resolve it.
7. **Draft** the final brief using only the verified points.

The whole pipeline usually completes in four to six LLM calls and costs under twenty cents in API fees at current token prices. More importantly, the output is verifiable because every claim in the brief traces back to a specific tool result.

## Tools and stack

I build these workflows in Python. My standard stack is:

- **Orchestration:** Lang
