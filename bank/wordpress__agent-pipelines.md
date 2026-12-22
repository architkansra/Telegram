# Agent pipelines

# Agent Pipelines I Actually Trust in Production

I built my first agent pipeline because I was tired of one giant prompt that did everything and failed silently. Six agents, one shared context store, and a queue in front. It took me three weekends to get it stable, and most of that work was not the AI part. It was the plumbing. Here is what I kept.

## What I Mean by a Pipeline

An agent pipeline is a sequence of small, specialized agents where the output of one becomes the input of the next, with a deterministic orchestrator in between. Not a single agent "thinking harder." Each agent has one job, a strict output schema, and a retry policy. The orchestrator decides routing, retries, and when to stop. Models can be swapped per stage.

I run mine with LangGraph for state and routing, Pydantic for schemas, Redis for the task queue, and Postgres for run logs. I have used CrewAI and AutoGen on smaller projects; LangGraph won once I needed branching and human-in-the-loop steps.

## The Shape That Survived

My current production pipeline has five stages:

1. **Intake agent** — classifies the request into one of nine categories and extracts entities. Small model, fast. Outputs JSON only.
2. **Planner agent** — given the category and entities, produces a numbered plan with a tool budget (max calls, max tokens).
3. **Executor agent** — runs the plan, calling tools. Runs in a loop capped at 8 iterations.
4. **Critic agent** — checks the executor output against the original request and a rubric. Returns pass or a list of specific defects.
5. **Formatter agent** — turns the approved result into the final artifact (markdown, JSON, email draft).

Between each stage, the orchestrator validates the schema. If validation fails twice, the run goes to a dead-letter queue and a human reviews it. That single rule removed most of my "mystery failures."

## Numbers That Matter to Me

- Median end-to-end run: 14 seconds
- P95: 47 seconds
- Tool calls per run, median: 3, cap: 8
- Cost per run: roughly $0.04 with a mix of a cheap model for intake/formatting and a stronger one for planning/execution
- Failure rate after schema validation and retries: under 2%, down from about 19% with the single-prompt version

The cost drop surprised me. Splitting the work let me use a small model for two stages, and the critic caught enough errors that I stopped over-engineering the executor prompt.

## The Details That Actually Mattered

**Idempotency keys.** Every run gets a key derived from the request hash plus a version string. If the same request arrives twice, the second one returns the cached result instead of re-running. This alone cut duplicate work by about 30% on my workload.

**Bounded context.** Each stage gets only what it needs. The executor never sees the full conversation history, just the plan and the tool outputs. Smaller context windows meant fewer hallucinations and cheaper calls.

**Explicit tool budgets.** The planner sets `max_tool_calls: 5` and the executor enforces it. Before this, an agent would happily loop 20 times calling the same search tool. Budgets are a safety feature, not just a cost feature.

**Deterministic routing.** The orchestrator, not an LLM, decides which agent runs next. LLMs are bad at state machines. I learned this the expensive way.

**Structured outputs everywhere.** Every agent returns JSON conforming to a Pydantic model. If it does not parse, retry once with the error appended, then fail. No free-text handoffs.

## The Honest Limitation

Here is the trade-off I cannot engineer away: pipelines compound latency. Five sequential stages means five sequential LLM calls minimum, and the executor loop adds more. For anything needing a response under about 5 seconds, this architecture is the wrong choice. I have a separate fast path — a single agent with two tools — for those cases, and I accept the higher error rate there.

Also, debugging is harder than with a single prompt. A bad final output could be the planner's plan, the executor's tool use, the critic's missed defect, or the formatter mangling a good result. I now log every stage's input and output with the run ID, and I built a small replay tool that re-runs one stage against saved inputs. Without that, I would have abandoned the whole approach.

## If You Are Starting

Start with two agents, not five: one that does the work, one that checks it. Add stages only when you can name the failure mode the new stage prevents. Measure cost and failure rate from day one, and keep a dead-letter queue. The pipeline is only worth it if the numbers improve. Mine did, but it took longer than I expected, and most of the value came from boring parts: schemas, retries, and logs.
