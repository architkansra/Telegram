# AI agent workflows

# How I Structure Reliable AI Agent Workflows (Without the Hype)

I used to think an AI agent was just a prompt with a fancy name. After a couple of production hiccups—timeouts during data lookups, response loops that chewed through my API credits, and a debugging session that lasted longer than the actual build—I started framing them as state machines with a few well-defined handoffs. What follows is the workflow pattern I keep coming back to, the tools that actually stick, and one hard truth I've learned about keeping them manageable.

## The Three-Layer Pattern That Actually Holds Up

Every workflow I trust separates concerns into three distinct layers. This isn't a rigid rule, but it’s the structure that keeps me from writing 200-line monolithic prompts that are impossible to troubleshoot.

1. **Input normalization** – Whatever enters the system gets mapped to a consistent schema first. I use a lightweight validator (JSON Schema or Pydantic, depending on the stack) so downstream agents aren't guessing what "user intent" looks like. This step rarely changes, and when it does, it's a clear, isolated edit.

2. **Orchestration** – This is where the actual decision-making happens. I keep the orchestrator thin: it routes to specialized sub‑agents, handles retries, and enforces timeouts. I've found that giving each sub‑agent a single, well-scoped task (e.g., "extract shipping address from this PDF" vs. "process the whole order") prevents the classic "jack of all trades, master of none" collapse.

3. **Output synthesis & hand-off** – The final layer assembles the response, validates it against the original schema, and either returns it to the user or passes it to the next system (a database update, a Slack notification, etc.). I also include a small "confidence score" or flag if any step fell back to a default, just so I know when to intervene.

## Tools I Keep Coming Back to

- **LangChain/LangGraph** – For the graph-based state management. I like that I can visualize the flow as nodes and edges, which makes spotting infinite loops trivial.
- **Tavily or Serper** – When the agent needs fresh web context, I hook in a search tool but cap the results to 3–5 items. This keeps costs predictable and prevents the model from drifting into irrelevant territory.
- **Redis or in‑memory store** – For short‑term conversation state. I don’t try to boil the ocean with long‑term memory yet; a simple key‑value cache per session works well for most interactive flows.
- **Cost tracking** – I wrap every call with a tiny middleware that logs token usage and estimated cost. Seeing a spreadsheet grow helps me decide when a more expensive model is actually worth it, and when a cheaper one suffices.

## One Honest Limitation I’ve Accepted

Long‑term memory is still the biggest bottleneck. I can stitch together session-level context, but if I need the agent to remember a preference from three months ago, I’m back to building my own storage layer or accepting that the context window will have to do the heavy lifting. I’ve stopped trying to force a single framework to handle both real‑time decision making and historical recall—it usually ends up being neither well.

## A Quick, Reproducible Setup

If you're just starting out and want something you can run locally without a hosted service, here’s the minimal stack I’d recommend:

1. Define a Pydantic model for your input/output.
2. Write a single orchestrator function that:
   - Validates the input.
   - Routes to one specialized tool (search, calculation, data fetch).
   - Returns a structured result.
3. Add a one‑liner that logs token usage and
