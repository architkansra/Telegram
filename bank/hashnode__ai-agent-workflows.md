# AI agent workflows

# Building Reliable AI Agent Workflows

I started automating repetitive research tasks by chaining language model calls together. What began as a single prompt evolved into a workflow where one agent drafts, another reviews, and a third decides whether the output is ready to ship.

An AI agent workflow is not just one model responding to one prompt. It is a directed sequence of model calls, each with a specific role, access to tools, and the ability to pass context—or hand off control—to the next step. In practice, this looks less like a chatbot and more like a small assembly line where language models are the workers.

## The pattern I use

For most of my workflows, I follow a five-step pattern:

1. **Planner** — Breaks the goal into 3 to 7 discrete sub-tasks.
2. **Worker** — Executes each sub-task using tools such as web search, a calculator, or a database query.
3. **Memory layer** — Stores retrieved facts in a vector store so later steps can reference them without re-fetching.
4. **Critic** — Reviews the worker's output against the original constraints and flags errors.
5. **Router** — Sends the output back to the worker if the critic finds issues, or forwards it to the final step if it passes.

I write the orchestration in Python. I use a vector store for short-term memory and a search API for grounding. Each model call has a hard timeout—usually 30 seconds—and I cap retries at four loops to prevent runaway cost.

## A concrete example

Here is a workflow I run for technical research:

- **Planner**: Given a topic, generate five sub-questions. Output format: JSON list.
- **Researcher**: For each sub-question, fetch three sources and extract the most relevant paragraph. Assign a relevance score from 0 to 10.
- **Filter**: Discard any source scored below 7. Keep the top two sources per sub-question.
- **Writer**: Draft a short briefing using only the kept sources. Include inline citations with URLs.
- **Critic**: Compare every factual claim in the draft against the cited URLs. Flag mismatches.
- **Router**: If the critic flags more than one issue, return the draft to the writer with the critic's notes. Otherwise, mark the briefing complete.

I set the writer temperature to 0.7 and the critic temperature to 0.3. The critic needs to be deterministic; the writer needs room to synthesize.

A typical run touches about twelve model calls and completes in under four minutes. If I skip the critic and router, the same pipeline finishes in under sixty seconds, but the error rate roughly doubles.

## One honest limitation

Debugging agent loops is difficult. When a critic rejects a draft and the router sends it back, the writer can produce a slightly different version that the critic rejects again. I once spent an afternoon tracing a loop where two agents disagreed with each other on alternating iterations. Without detailed trace logging—recording which agent spoke, what tools it called, and why the router made its decision—I would not have found the cause. The trade-off is clear: more agents mean better quality, but they also mean more failure modes and higher latency. I only add agents when accuracy matters more than speed.

If you are building your first workflow, start with two agents: one to generate, one to verify. Add memory and tools only after the basic loop is stable.
