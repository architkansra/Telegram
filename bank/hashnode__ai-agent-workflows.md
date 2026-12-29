# AI agent workflows

# Building AI Agent Worksheets That Actually Finish

The first agent I built ran for forty minutes and cost twenty dollars before I killed the process. It had no step limit, no state checkpoint, and a prompt that kept asking itself to "improve" the answer forever. I learned that an agent workflow is not just a chain of LLM calls. It is a controlled loop with a hard stop, a memory layer, and a way to inspect what went wrong without replaying the entire run.

Here is how I structure agent workflows now, the tools I use, and where the approach still breaks down.

## What I mean by an agent workflow

I treat an agent as a program that decides which tool to call next based on the result of the previous tool. A standard prompt chain is linear: input goes in, output comes out. An agent loops. It can call a web search, read the output, decide the search was insufficient, and run a second query with different keywords.

The four pieces I always define are:

1. **The model** – the reasoning engine that picks actions.
2. **The tools** – functions the model can invoke, such as a calculator, a database reader, or an API caller.
3. **The state** – what the agent remembers between steps.
4. **The router** – logic that decides whether to continue, hand off to a human, or halt.

Without a router with a maximum iteration count, an agent is just an expensive infinite loop.

## The loop I use

Every agent I deploy follows the same four-step cycle:

1. **Plan** – The model receives the current state and chooses the next tool, or decides the task is complete.
2. **Act** – The system executes the chosen tool and captures the raw output.
3. **Observe** – A validation step parses the output. If the tool returns an error or malformed JSON, the system records the failure instead of passing it back to the model unfiltered.
4. **Reflect** – The model judges whether the goal is met. If not, it updates the state and returns to step one.

I cap this cycle at five iterations. If the agent has not produced a final answer by then, it escalates to a human reviewer with the full trace attached. Five iterations is enough for most research, extraction, or triage tasks, and it prevents cost runaway.

## My default stack

I write these workflows in Python. My standard stack looks like this:

- **LangGraph** for orchestrating the agent graph and managing state transitions.
- **Redis** for checkpoints, so if the process crashes mid-run, I can resume from the last saved state instead of starting over.
- **OpenAI or Anthropic** APIs for the model layer, depending on whether I need stronger function-calling or larger context windows.
- **Pydantic** to define strict schemas for every tool input and output. If a tool is supposed to return a list of URLs, the schema enforces it before the agent sees the result.

For tool execution, I wrap every external call in a thirty-second timeout and three exponential backoff retries. External APIs fail unpredictably, and the agent should not treat a transient 502 as a reasoning failure.

## A concrete example: document triage

I recently built a workflow that ingests support tickets and routes them to the correct team. The graph looks like this:

1. **Receive ticket** – Raw text enters the state object.
2. **Classify** – The model reads the ticket and selects a category from a fixed list: billing, technical, account, or spam.
3. **Extract entities** – A second tool pulls out order numbers, email addresses, or error codes using a regex fallback if the model output is incomplete.
4. **Enrich** – If the category is technical, the agent queries an internal knowledge base API for
