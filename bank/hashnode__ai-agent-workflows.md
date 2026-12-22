# AI agent workflows

# The Agent Workflow I Actually Run in Production (And Where It Breaks)

Six weeks of debugging taught me that the difference between a demo agent and a production agent isn't the model. It's the loop.

I'll walk through the exact setup I use for a research-and-draft agent that pulls from internal docs, checks facts against a knowledge base, and produces a first draft. No frameworks that promise magic. Just a state machine, three tools, and a grader.

## The shape of the loop

The agent runs on a simple cycle:

1. Plan a sub-task
2. Call one tool
3. Observe the result
4. Decide: continue, retry, or stop

That's it. I resisted adding branching logic for months. The first time I tried a "parallel tool call" branch, I spent a week debugging race conditions in the observation merging. Keeping it strictly sequential cut my failure rate from ~34% to ~9% on my eval set.

The state I persist between iterations is small: the original goal, a list of completed sub-tasks, the last tool result, and a running token budget. Everything else gets thrown away. Big context windows are a trap here — once I started stuffing full tool outputs into context, the agent started hallucinating constraints that weren't there.

## The three tools

- **search_docs(query)** — semantic search over ~12,000 internal chunks in Qdrant, top-k 6
- **fetch_chunk(id)** — pulls the full text of one chunk (max 1,
