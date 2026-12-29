# AI agent workflows

# How I Build AI Agent Workflows That Actually Run

I spent three months debugging an agent that kept rewriting the same paragraph forever. It had access to a search tool, a document editor, and a critique prompt. The loop never closed because the critic always found something to fix. That failure taught me how to design agent workflows with hard boundaries instead of hoping the model figures it out.

## What I mean by agent workflow

To me, an agent workflow is a directed graph. Each node is an LLM call with a specific job—planning, searching, writing, reviewing—and each edge is a rule that decides what happens next. The LLM does not roam freely. It moves through states I define, and it stops when I tell it to stop.

The core pieces I always include:

- **State**: A shared object that carries context between nodes. In my setup, this is usually a JSON blob with fields like `draft`, `research_notes`, `review_feedback`, and `iteration_count`.
- **Tools**: Functions the agent can call, such as web search, database lookup, or file write. I keep the list short—three to five tools maximum—because every extra tool increases the chance of a bad tool call.
- **Orchestration**: The logic that routes execution. I use LangGraph for this, but the pattern works in CrewAI or plain Python with a state machine.

## My standard stack

- **Language**: Python 3.11+
- **Orchestration**: LangGraph (state graphs with checkpoints)
- **Models**: One smaller, cheaper model for routing and formatting; one larger model for reasoning and writing. I set the planner temperature to 0.2 and the writer temperature to 0.7.
- **Memory**: PostgreSQL for checkpoints so a paused workflow can resume exactly where it left off.
- **Safety layer**: Redis for rate limiting per user, and a hard dollar cap per workflow run.

## A concrete workflow: research, write, review

Here is the exact graph I run for a content pipeline:

1. **Planner node**: Takes a topic and returns a research plan with three search queries. Output goes into `research_notes`.
2. **Search node**: Runs the queries in parallel, saves snippets to state. Max two rounds of search.
3. **Writer node**: Produces a draft from `research_notes`. Temperature 0.7.
4. **Reviewer node**: Checks the draft against a rubric (accuracy, tone, length). Returns pass/fail plus specific feedback.
5. **Router edge**: If the reviewer passes, move to publish. If it fails and `iteration_count` is under 3, go back to the writer with feedback appended. If it fails at iteration 3, flag for human review and stop.

The recursion limit is set to 10. Without that, a bad reviewer prompt can burn through an API budget in minutes.

## Guardrails that keep it from running away

I never let an agent loop indefinitely. Every workflow has:

- **Max iterations**: Usually 3 to 5 per task. After that, the workflow escalates to a human.
- **Timeout per node**: 30 seconds. If an LLM call hangs, the graph fails fast instead of blocking forever.
- **Tool call limit**: No more than 8 tool calls per run. This stops search agents from spiraling into infinite lookup loops.
- **Cost cap**: I calculate an estimated cost per run and kill the graph if projected spend exceeds $0.50.

These limits mean some runs fail. That is acceptable. A failed run is cheaper than a runaway agent.

## The honest trade-off

The biggest trade-off is observability. Because the workflow is non-deterministic—two runs with the same input can take different paths—you cannot
