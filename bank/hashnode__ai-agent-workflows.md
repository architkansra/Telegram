# AI agent workflows

# Building Reliable AI Agent Workflows: A Step-by-Step Framework

The first agent I built looped for fourteen hours and cost me $87 in API calls before I killed the process. It had no exit condition, no step limit, and no way to tell when it was stuck. Since then, I have shipped three agent workflows that run unattended in production, and the difference was not a better model. It was a stricter boundary around what the agent is allowed to do.

An AI agent workflow is a loop where a model decides which tool to call, executes that tool, reads the result, and decides again until a goal is met. Without hard constraints, that loop is an open-ended expense. I treat every agent like a state machine with a budget, a timeout, and a kill switch.

## The Stack I Use

- **Orchestration:** LangGraph with Python
- **State storage:** PostgreSQL for checkpoints, Redis for rate-limit counters
- **Model access:** Anthropic and OpenAI APIs
- **Tools:** A read-only SQL wrapper, a search API client, and an SMTP sender

I keep the stack small. Adding more frameworks adds more failure modes.

## Step 1: Define the Goal State Before Writing Code

I start by writing the exit condition in plain language. For a research agent, the goal might be "return three verified sources with URLs and a one-paragraph summary." For a data agent, it might be "write the cleaned CSV to disk and email the link."

I translate that into code as a boolean function:

```python
def is_complete(state):
    return len(state["verified_sources"]) >= 3
```

If I cannot define completion in one sentence, I do not build the agent yet.

## Step 2: Cap Every Loop

An agent without an iteration cap is a credit-card trap. I set a hard limit of ten reasoning steps per run. If the agent reaches step ten without meeting the goal state, it returns the best partial result it has and stops.

I also enforce a per-step timeout of thirty seconds. Tool calls hang. APIs go silent. A thirty-second ceiling keeps the pipeline from blocking forever.

## Step 3: Build Tools That Fail Predictably

Each tool returns either a success payload or a structured error object. I never let a raw exception bubble into the model's context window. If the search API returns a 429, my wrapper catches it, waits two seconds, retries once, and returns `{"error": "rate_limited", "retry_after": 2}` so the model can decide whether to back off or switch tools.

I also strip PII from tool outputs before they go back to the model. A database tool should not return full credit-card numbers just because the agent asked for customer records.

## Step 4: Add Checkpoints So Crashes Do Not Mean Starting Over

LangGraph checkpoints every node to PostgreSQL. If the process dies at step seven of ten, I can resume from step seven with the full conversation history intact. I checkpoint after every tool execution, not just at the end of the run.

This matters because long-running agents sometimes get interrupted by deployments, network blips, or instance preemption. Without checkpoints, you pay for the same tokens twice.

## Step 5: Set a Monetary Budget Per Run

I track token usage in Redis and hard-stop the agent if estimated cost exceeds five dollars for a single execution. The model does not see this budget; my orchestration layer does. When the limit is hit, the agent returns a gracefully truncated answer rather than burning an unbounded amount.

## Observability Is Not Optional

I log every agent decision: which tool was selected, what arguments were passed, what the tool returned, and how many tokens the exchange consumed. I review these logs weekly to find loops where the agent
