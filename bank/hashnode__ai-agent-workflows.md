# AI agent workflows

# Building Reliable AI Agent Workflows: A Practical Framework

I spent three months debugging an agent that kept rewriting the same paragraph. It had access to web search, a document database, and a writing model, but without a fixed workflow, it looped between search and draft until it hit the token limit. That taught me the difference between an LLM chat and an agent workflow: the workflow is the guardrail, not the model.

An AI agent workflow is a directed graph where an LLM decides which tools to call, in what order, and when to stop. I build them with four non-negotiable parts: a trigger, a planner, executors, and a validator.

## The four parts I use in every agent workflow

**Trigger.** The entry point. I use webhooks for user-initiated runs and cron schedules for background jobs. Manual triggers live in a simple admin panel with a text input and a "Run" button.

**Planner.** An LLM node that receives the user goal and outputs a structured plan, not a freeform answer. I limit it to four steps max. If it proposes more, I reject the plan and ask for a simpler one.

**Executors.** Tool-wrapped functions that do one thing: search the web, query a database, send an email, or parse a PDF. Each executor has a hard 30-second timeout. If it exceeds that, the workflow marks it failed and moves to the next step or halts.

**Validator.** A deterministic check before state passes forward. It verifies JSON schema, confirms required fields exist, and ensures no empty strings slipped through. If validation fails, the workflow retries the previous step once before escalating.

## A concrete example: research-to-draft agent

I built a workflow that takes a topic, researches it, and returns a short briefing document. Here is the stack I use:

- **Orchestration:** LangGraph (Python)
- **Model:** A 128k context chat model with tool-calling enabled
- **Search tool:** Serper.dev API
- **Memory:** PostgreSQL with checkpoints saved after every node
- **Observability:** LangSmith for tracing runs
- **Alerts:** Slack webhook for failed runs

### Step 1: Define the state schema

I track everything in a shared state object that passes between nodes:

```python
class AgentState(TypedDict):
    messages: list
    topic: str
    research_notes: list
    draft: str
    step: int
    error_count: int
```

The `step` counter prevents infinite loops. I cap it at eight. Once it hits eight, the workflow ends regardless of completion.

### Step 2: Build the planner node

The planner receives the topic and returns a list of sub-tasks. My system prompt looks like this:

> You are a research coordinator. Break the user's topic into at most four discrete research tasks. Output valid JSON only. Do not write the final answer.

Example output:

```json
{
  "tasks": [
    "Find recent market size for vertical SaaS in healthcare",
    "Identify three major competitors and their pricing models",
    "Summarize common customer complaints from review sites"
  ]
}
```

If the model returns invalid JSON, the validator catches it and the planner retries once with a stricter prompt.

### Step 3: Build executor nodes

Each task routes to a search executor. The executor calls the search API, fetches the top three results, and saves snippets to `research_notes`. I enforce these limits:

- Maximum 8 tool calls per full run
- 30-second timeout per tool call
- 2 automatic retries on network failure
- 1 human escalation if retries exhaust

### Step 4: Add conditional edges

After
