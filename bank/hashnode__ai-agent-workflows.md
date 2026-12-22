# AI agent workflows

# How I Build AI Agent Workflows That Actually Ship

I spent my first six months building agent demos that looked magical in recordings and collapsed the moment a real user touched them. The gap between a demo and something I actually bill clients for came down to three decisions: a hard step budget, structured handoffs between agents, and a human checkpoint before any external action. Below is the exact workflow I use now, with the numbers and failure modes included.

## What I mean by "agent workflow"

A single LLM call with a long prompt is not an agent workflow. In my usage, an agent workflow has three properties:

1. **State that survives a failure** — if step 4 breaks, steps 1–3 are not lost.
2. **A decision point** — at least one step where the model chooses between two or more paths.
3. **A boundary** — a place where the system stops and a human or a guardrail approves the next move.

If your system has none of those, you have a pipeline, not an agent workflow. Pipelines are fine. Calling them agents just sets the wrong expectation.

## The stack I actually run

I keep the stack boring on purpose. Boring stacks are debuggable at 2 a.m.

- **Orchestration:** LangGraph for stateful graphs. I tried CrewAI and AutoGen first; both were faster to start and harder to inspect later.
- **Reasoning model:** Claude Sonnet for planning and critique. I reserve the heavier model for the planning node only.
- **Fast model:** GPT-4o-mini for classification, routing, and extraction. Roughly 4x cheaper than using the reasoning model everywhere.
- **Web fetch:** Firecrawl, with a 15-second timeout per page.
- **Memory:** Pinecone for long-term retrieval; in-graph state for short-term context.
- **Tracing:** LangSmith on every run. If a run is not traced, it did not happen.

Monthly infrastructure cost for a client with ~2,000 runs: about $45–$90, depending on how much web fetching they trigger.

## The workflow template

Every agent I ship follows the same six-node graph. I have tried skipping nodes to save time; it always comes back to bite me.

1. **Intake** — parse the user request into a structured object: goal, constraints, output format, deadline.
2. **Plan** — the reasoning model produces a numbered plan with at most 8 steps. The "at most 8" rule is not arbitrary; beyond 8 steps, error compounds faster than progress.
3. **Execute** — a loop that runs one plan step at a time. Each step gets its own model call with only the context it needs, not the whole history.
4. **Critique** — a separate model call with a different system prompt asks: "What is wrong with this output?" This node alone cut my client-reported error rate by roughly 40%.
5. **Gate** — a human-in-the-loop checkpoint for any action with side effects: sending email, writing to a database, posting publicly, spending money.
6. **Deliver** — format the approved result and log the run.

## A concrete example: the research-and-draft agent

A client sells B2B software and wants weekly competitor briefs. Here is how the graph runs.

- **Intake:** goal = "brief on Competitor X's pricing changes this month"; output = 600-word memo.
- **Plan:** 6 steps — fetch pricing page, fetch changelog, fetch two review sites, extract deltas, draft memo, critique draft.
- **Execute:** steps 1–4 run with the fast model doing extraction. Web fetch has a 15-second timeout and a 3-retry cap.
- **Critique:** the reasoning model reads the draft and the source excerpts and returns a list of unsupported claims. If the list is non-empty, the draft goes back to step 5 with the critique attached.
- **Gate:** the account manager approves or rejects before the memo is emailed.
- **Deliver:** memo sent, run logged, sources archived.

End-to-end latency: 18–35 seconds. Cost per run: $0.06–$0.11. The client runs it 40 times a month.

## The guardrails that matter

These are the ones I actually enforce, not the ones I put in a slide deck.

- **Step budget of 8.** If the plan exceeds 8 steps, the graph refuses to execute and asks the user to narrow scope. This single rule prevents most runaway-cost incidents.
- **Context window discipline.** Each execute node receives at most 6,000 tokens of prior context. I summarize older steps into a 300-token rolling summary instead of passing full history.
- **Retry cap of 3 per step.** After 3 failures, the step is marked failed and the graph routes to a fallback that returns a partial result plus an error note.
- **Tool allowlist.** Agents can only call tools I explicitly register. No "search the web" as a catch-all; I register specific fetch functions with fixed schemas.
