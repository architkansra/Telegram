# AI agent workflows

# Building AI Agent Workflows That Actually Finish

I stopped treating AI agents like chatbots after one of mine spent forty dollars in API calls researching a single competitor and never produced a report. The problem was not the model. It was the workflow.

## What I mean by an agent workflow

An agent workflow is a loop: the model plans a step, calls a tool, reads the result, and decides whether to continue or stop. It is not a single prompt. It is a program where the LLM is the runtime.

A chatbot answers and ends. An agent workflow keeps going until a success condition is met or a hard limit is hit.

## My standard stack

I use Python, an LLM API with structured output (JSON mode), and a state file. Tools are plain functions with type hints. I avoid heavy orchestration frameworks until the logic actually needs them.

My minimal setup looks like this:

- **Planner:** LLM with temperature 0.2, output forced to JSON
- **Executor:** Python function registry
- **Critic:** Separate LLM call that scores the result against the success criteria
- **State:** A JSON file that stores the goal, completed steps, and remaining budget

## The workflow I follow

### 1. Define the goal and the stop condition

Before writing code, I write down what "done" looks like. For a research task, done might mean: three verified sources, a summary under 300 words, and a CSV file saved to disk. If the agent cannot reach that state, it must stop anyway.

### 2. Build the tool set

Each tool is a standalone function. Examples:

- `web_search(query: str) -> str`
- `read_file(path: str) -> str`
- `write_csv(data: list, path: str) -> bool`
- `calculator(expression: str) -> float`

I give every tool a strict schema and a timeout. A web search gets thirty seconds. A file read gets five. If a tool hangs, the whole workflow does not hang with it.

### 3. Run the plan-act-observe loop

The loop runs for a maximum of five iterations. Each iteration:

1. The planner reads the current state and picks the next tool.
2. The executor runs the tool and captures the output or error.
3. The critic checks whether the goal is met.
4. If not, the state updates and the loop repeats.

If the critic says "not done" five times, the workflow aborts and returns the best partial result it has.

### 4. Add memory with limits

Short-term memory is the last three tool results passed back into the planner's context window. Long-term memory is a vector store of previous successful workflows, but I only query it when the planner is stuck. I keep context under 8,000 tokens to control cost and latency.

### 5. Enforce a budget

I track token usage and tool calls in the state file. The workflow stops automatically if it hits a dollar limit or a token ceiling. This prevents the forty-dollar competitor report from happening again.

## A concrete example

I once built a workflow to audit a list of fifty URLs for broken links and missing meta descriptions.

- **Tool 1:** Fetch HTML (timeout 15 seconds)
- **Tool 2:** Parse links and meta tags
- **Tool 3:** Write results to a spreadsheet

The planner processed URLs in batches of ten. After each batch, the critic checked the error rate. If more than 30 percent of fetches failed, the workflow paused and alerted me instead of blindly continuing. The full run took about eight minutes and cost under two dollars.

## The honest limitation

Agent workflows are non-deterministic. The same input can produce a different plan on a different run, which makes debugging
