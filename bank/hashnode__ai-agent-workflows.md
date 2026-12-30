# AI agent workflows

# How I Build AI Agent Workflows That Don't Collapse in Production

I spent three months watching a perfectly good demo agent die in production before I understood the actual problem. The demo worked. The logs were clean. Then real users fed it malformed requests, ambiguous goals, and a PDF with a scanned table, and it looped 40 times before timing out. The model wasn't the issue. The workflow around it was.

This is the stack and the patterns I settled on after that failure. Nothing here is theoretical; every number comes from runs I've measured.

## The one rule I start with

An agent is a loop with tools. That's it. Everything else is guardrails on that loop.

I build every workflow on LangGraph with a checkpointer (Postgres in production, SQLite locally). The reason: when a run fails halfway, I need to inspect the exact state, replay from a node, and resume. Plain LangChain chains hide state. LangGraph exposes it as a graph I can read like a flowchart.

## The architecture I reuse

Three layers, always in this order:

1. **Router.** A small classifier (often just a function calling a cheap model like `gpt-4o-mini`) decides which branch handles the request. It does not execute anything. It returns one of four labels: `answer_directly`, `research`, `action`, `clarify`.
2. **Planner.** For `research` and `action`, a separate node writes a short plan: a list of 2-5 steps, each a tool name plus arguments. The plan is JSON, validated with Pydantic before it reaches any tool.
3. **Executor.** A ReAct loop that walks the plan, calls tools, and appends observations. Capped at 12 iterations. Hard stop, no exceptions.

The separation matters because the planner is where I catch bad ideas cheaply. A malformed plan costs one model call. A malformed execution costs tool calls, API rate limits, and user trust.

## Tools: fewer, stricter, typed

I give each agent at most six tools. Past that, tool selection accuracy drops measurably (in my tests, from ~94% with four tools to ~78% with nine, same model, same prompt). Each tool has:

- A Pydantic input schema with `Field(description=...)` on every parameter. The description is half the prompt engineering.
- A typed return. No free-text blobs. If a tool returns search results, it returns a list of `{title, url, snippet}` dicts, not a concatenated string.
- An explicit timeout (8 seconds default, 30 for anything touching a browser).
- An allowlist of which agents can call it. A read-only research agent cannot call the email-sending tool. Period.

## Memory and state

I use two stores:

- **Short-term:** the LangGraph checkpoint. Full message history, tool outputs, plan. This is what makes replays possible.
- **Long-term:** a Postgres table keyed by `user_id`, storing a compact summary (not the raw history). I summarize with a cheap model every 5 turns and keep the last 8 messages verbatim. Full history in the prompt is how you burn $40 on a single long conversation.

Cost check on a typical run: routing call ~$0.0003, plan ~$0.002, execution with 4 tool calls ~$0.04-0.12 depending on whether I use `gpt-4o` or `claude-sonnet-4`. Total per task lands around $0.05-0.15. Latency 8-22 seconds end to end.

## The guardrails that actually save me

- **Iteration cap of 12.** Not negotiable. If the agent can't finish in 12 steps, the task is either ambiguous or the tools are broken. Either way, stop and ask the human.
- **No destructive tool without a human approval node.** Sending email, writing to a database, deleting files: these are separate graph nodes that pause for confirmation. I pass a `thread_id` and resume later.
- **Structured output for the final answer.** The last node produces a Pydantic object, not prose. I render prose from it. This makes the output testable.
- **A "stuck" detector.** If the agent calls the same tool with the same arguments twice in a row, I break the loop and return a failure message. This catches the most common failure mode (the model retrying a broken tool call forever).
- **Context pruning.** Tool outputs older than 3 turns get summarized to one line. Raw tool output is the #1 cause of context bloat and silent quality degradation.

## What I test

I keep 40 golden tasks in a YAML file. Each has an input, expected tool sequence (not exact, just the set), and a rubric. I run the suite on every change to the prompt or tool set. Pass rate below 90% blocks deploy. This sounds heavy but it's a 20-minute CI job and it has caught regressions that a manual spot-check never would.

## The honest limitation

Here's the trade-off I won't pretend away: agents are worse than deterministic pipelines for any task where the steps are known in advance. If I can write the workflow as a fixed sequence of function calls, I do that instead, and I only reach for an agent when the path genuinely depends on intermediate observations. Every agent I've shipped has at least one path that occasionally does something weird
