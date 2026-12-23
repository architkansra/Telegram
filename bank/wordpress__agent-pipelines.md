# Agent pipelines

# Building Agent Pipelines That Don't Break in Production

I spent three weeks last year watching a five-agent workflow collapse on me every time a single upstream step returned malformed JSON. That was the moment I stopped treating agent pipelines as "just prompt chaining" and started treating them like distributed systems. Here is what I wish someone had told me before I wired up my first one.

## What an Agent Pipeline Actually Is

An agent pipeline is a sequence of LLM-driven steps where the output of one agent becomes the input to the next, often with tool calls, branching, and retries in between. Think of it less like a chatbot and more like an ETL job where each transform step can reason, call APIs, and decide what to do next.

The pieces I keep coming back to:

- **A router** that decides which agent handles a given input.
- **A worker agent** that does the actual task with tools.
- **A critic or validator** that checks the worker's output before it moves downstream.
- **A state store** so any step can be resumed if it fails halfway.
- **An orchestrator** that tracks retries, timeouts, and handoffs.

Skip any one of these and you will find out which one at 2 a.m.

## The Pattern I Default To: Plan, Execute, Verify

Most of my production pipelines follow three stages.

**Plan.** One agent (usually a cheaper, faster model) reads the user request and emits a structured plan: a JSON array of steps, each with a tool name, arguments, and a success condition. I force JSON schema validation here. If parsing fails, I retry with a stricter prompt up to three times, then fail loudly.

**Execute.** Each step runs in its own agent call with a timeout of 30 seconds and a max of two retries with exponential backoff starting at 500ms. Tools are wrapped so that any exception becomes a structured error object, not a crash. The worker sees the error and decides whether to retry, skip, or abort.

**Verify.** A separate agent (different model family when possible, to avoid shared blind spots) checks the final output against the original request. It returns a pass/fail plus a one-line reason. On fail, the pipeline loops back to planning with the failure reason appended to the context.

This loop catches roughly 80% of the errors I used to ship to users.

## Concrete Numbers From My Last Project

- Average pipeline run: 4.2 seconds for simple tasks, 11 seconds for multi-step ones.
- Token cost per successful run: about $0.018 using a mix of a small planner and a mid-size worker.
- Retry rate after adding the critic: dropped from 23% to 6%.
- One tool (a web fetcher) caused 60% of all timeouts until I added a 2-second hard cutoff and a cached fallback.

Those numbers come from a customer-support triage pipeline processing roughly 1,200 requests per day.

## Tooling I Actually Use

I am not married to one framework. The stack I reach for most often:

- **LangGraph** when I need explicit state machines and human-in-the-loop checkpoints.
- **Temporal** when durability and retries matter more than speed. It is heavier to set up but I have never lost a run to a process restart.
- **Pydantic** for every schema, including agent outputs. If it does not validate, it does not proceed.
- **Redis** for short-lived state and idempotency keys.
- **OpenTelemetry** tracing on every agent call. I log the prompt, the tool calls, the latency, and the cost. Without this, debugging is guessing.

One thing I do not do: put everything in one giant prompt. I tried that for two months. It worked in demos and failed in production.

## A Failure Mode Worth Naming

The biggest silent killer is **partial success**. Agent 3 of 5 succeeds, writes something plausible but wrong to the state store, and agents 4 and 5 build on it confidently. By the time the critic runs, the error is buried three layers deep and the reason string is vague.

My fix is boring: every agent must emit a confidence score between 0 and 1 alongside its output, and any score below 0.7 routes to a human review queue instead of downstream. I also store the raw output of every step, never just the parsed version, so I can replay a run from any point.

## The Honest Trade-Off

Agent pipelines are slower and more expensive than a single well-prompted model call. For a task that one agent can do in 800ms, splitting it into three stages with validation will cost you 3-4x the latency and 2-3x the tokens. I only pay that cost when the downstream failure cost is higher than the latency cost. For low-stakes, high-volume work, a single agent with a good prompt and a retry loop wins. Do not over-engineer just because the architecture is interesting.

## Where I'd Start If I Were Building One Tomorrow

1. Write the single-agent version first. Measure its failure rate.
2. Add a validator only if failures are costly.
3. Add planning only when tasks are multi-step and unpredictable.
4. Add durability (Temporal or equivalent) only when you cannot afford to lose in-flight work.
5. Instrument everything from day one.

The pipelines that have survived for me are the ones I built in that order, not the ones I designed on a whiteboard.
