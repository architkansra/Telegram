# AI agent workflows

# I Built 14 AI Agent Workflows So You Don't Have To: Patterns That Actually Survive Production

I run a small consulting practice where I build AI agent workflows for clients who have already burned money on demos that looked great in a Loom video and fell apart on real inputs. This is the field guide I wish someone had handed me before I lost three weeks debugging an agent that kept re-querying the same API endpoint in a loop.

## What "Agent" Means When You Stop Marketing

Strip away the launch tweets. An agent workflow is a program where an LLM makes a decision about what to do next, performs an action through a tool, observes the result, and decides again. That loop — plan, act, observe, reflect — is the whole thing. Everything else is plumbing.

The moment you accept that definition, two consequences follow. First, determinism is gone; you are now running a probabilistic state machine. Second, the failure modes shift from "syntax error" to "quietly wrong for four hours before anyone notices."

I design every workflow around those two facts.

## The Four Patterns I Actually Ship

After 14 workflows across six clients, I have settled on four patterns. Each one solves a specific shape of problem.

### 1. The ReAct loop for bounded tasks

A single agent with three to six tools, a hard cap on iterations, and an explicit stop condition. I set `max_iterations=8` by default and require the model to return a structured `{"done": bool, "reason": str}` object every cycle. If it hits eight cycles without `done=true`, the workflow aborts and routes to a human queue.

This pattern handles about 60% of what clients ask for: "read these 12 PDFs and extract a compliance table," "classify these 400 support tickets into our taxonomy," "find the three most relevant internal docs for this question."

### 2. Planner-executor split for long tasks

One expensive model writes a plan as a JSON array of steps. A cheaper model executes each step with its own tools. The planner runs once; the executor runs N times. On a 12-step research task, this cut my token bill from roughly $4.20 to $0.90 per run while keeping output quality within 5% on my eval set.

The trick is making the plan steps atomic and independently verifiable. "Research competitor pricing" is a bad step. "Fetch pricing page for vendor X and extract the enterprise tier monthly rate" is a good step.

### 3. Map-reduce over documents

For anything over 30 pages, I chunk, summarize each chunk in parallel with cheap calls, then reduce with one strong call. Chunk size matters more than people think. I use 1,800-token chunks with 200-token overlap. Below 1,200 tokens I lose too much context; above 2,500 tokens the per-chunk summaries start dropping specifics.

### 4. Human-in-the-loop checkpoints

Not a pattern so much as a discipline. Any action with external side effects — sending an email, writing to a database, posting to a CMS — passes through a checkpoint where a human approves a rendered preview. I build the preview as a plain text diff, not a chat message, because reviewers scan diffs faster than prose.

## The Tool Layer That Survived

I have standardized on a boring stack because boring stacks page me less at 2 a.m.

- **Orchestration:** LangGraph for stateful loops, plain Python for linear pipelines. I stopped using AutoGen after two projects; the abstraction cost exceeded the benefit.
- **Models:** Claude Sonnet for planning and synthesis, Claude Haiku for execution and classification, GPT-4o-mini as a fallback when a client is already on Azure. I pin model versions by string rather than using "latest" aliases. A `latest` alias silently changed behavior once and cost me a day.
- **Tools:** Function calling with strict JSON schemas. Every tool returns `{"ok": bool, "data": ..., "error": str}`. No exceptions thrown across the boundary.
- **Memory:** Postgres with pgvector for retrieval, Redis for short-term state. I tried three vector databases; Postgres won on operability.
- **Observability:** LangSmith traces plus a custom logger that records every tool call, its arguments, and its result. When something breaks, I need the exact tool call, not a summary.

## The Eval Harness I Refuse to Skip

Every workflow ships with an eval set of 40 to 120 cases before it touches production traffic. I build them by hand from real inputs, never from synthetic data. Synthetic evals measure whether the model can pass your imagination of the problem, which is not the problem.

Each case has an input, an expected output in structured form, and a grading function. For extraction tasks I use exact-match on normalized fields. For classification I use F1 per class. For open-ended synthesis I use an LLM judge with a rubric, calibrated against 20 human-graded examples until the judge agrees with me 90% of the time.

I run the full eval set on every model change, every prompt change, and every tool schema change. A run takes roughly four minutes and costs about $3. I consider that the cheapest insurance I have ever bought.

## The Honest Limitation

Here is the trade-off I will not dress up. Agent workflows are hard to make deterministic, and your clients will ask you to make them deterministic. You cannot promise that. What you can promise is a bounded error rate measured on a held-out eval set, plus a checkpoint for anything destructive. I have walked away from two contracts where the buyer wanted 100% accuracy on open-ended extraction. That bar does not exist, and pretending otherwise is how consultants get fired.

## A Checklist Before You Ship

1. Hard cap on iterations, enforced in code not in the prompt.
2. Every tool returns a structured result; the model never parses free text from a tool.
3. Eval set built from real inputs, run before and after any change.
4. Checkpoint before any external side effect.
5. Pinned model versions.
6. A human queue for failures, not a retry loop.
7. A cost ceiling per run, enforced by aborting at a dollar threshold.

Item seven is the one everyone skips. I skipped
