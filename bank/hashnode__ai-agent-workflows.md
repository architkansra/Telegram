# AI agent workflows

# How I Build AI Agent Workflows That Run Without Babysitting

The first agent I built sent the same follow-up email to a client three times because it had no memory of what it had already done. It was just a prompt wrapped in a loop, not a workflow. I learned the hard way that an agent needs three things: a model that can call tools, a state that persists between steps, and an orchestrator that decides when to stop.

Here is how I build agent workflows now, the tools I use, and the one trade-off I accept every time.

## What separates a workflow from a chain

A standard prompt chain is linear: input goes in, output comes out. An agent workflow loops. The model looks at the current state, picks a tool, runs it, observes the result, and decides whether to continue or finish.

I treat the state as a structured object, not a chat transcript. For a research-and-write workflow, my state usually contains:

- `topic`: string
- `sources`: array of URLs and summaries
- `draft`: string
- `review_notes`: array of strings
- `iteration_count`: integer
- `max_iterations`: integer (set to 5)

This structure keeps the agent from wandering forever. Without a hard cap, I once watched an agent burn through $12 of API calls refining the same paragraph.

## The stack I use

I keep the stack boring so I can debug it at 2 a.m.

- **Orchestration:** LangGraph (Python). It gives me explicit nodes and edges, plus built-in state persistence.
- **Model:** A frontier LLM accessed via API, with temperature set to 0.2 for tool-calling steps and 0.7 for creative writing steps.
- **Vector store:** Supabase with pgvector, for storing source material the agent can retrieve.
- **Scheduling and triggers:** n8n, which kicks off the LangGraph run when a new record appears in a database.
- **Secrets and environment:** `.env` file locally, environment variables in production. Never hardcode API keys.

I avoid vendor-specific agent platforms because I want to own the state machine. If the provider changes pricing or deprecates a model, I can swap the LLM layer without rewriting the workflow graph.

## A concrete workflow: research, draft, review, publish

This is the exact flow I run for content production. It has five nodes.

**Node 1: Plan.** The model receives the topic and returns a list of search queries and a hypothesized outline. Output goes into `sources` as empty placeholders.

**Node 2: Retrieve.** For each query, the agent calls a search tool, fetches the top three results, and summarizes each into under 200 words. Summaries are stored in `sources` with their URLs.

**Node 3: Draft.** Using the summaries, the model writes a first draft. I limit this step to one LLM call with a maximum of 1,000 output tokens to control cost.

**Node 4: Review.** A second model instance, prompted as a strict editor, reads the draft and returns a list of issues: factual gaps, tone problems, missing citations. These go into `review_notes`.

**Node 5: Revise or finish.** If `review_notes` is not empty and `iteration_count` is below 5, the agent increments the counter and returns to Node 3 with the notes. Otherwise, it moves to a final publish node that pushes the draft to a CMS via API.

Each full run costs roughly $0.30 to $0.60 in API calls, depending on source length, and takes between 45 seconds and three minutes.

## Error handling and human-in-the-loop

Agents fail in ways that deterministic
