# Agent pipelines

# How I Build Agent Pipelines That Don't Collapse Mid-Run

I spent the better part of a year building agent pipelines that looked great in demos and broke the moment real traffic hit them. The failure mode was always the same: agents would silently drop context, tool calls would fire out of order, and by step four the whole chain had hallucinated its way into nonsense. What fixed it wasn't a fancier model. It was a boring, mechanical discipline about state, handoffs, and validation. Here's the architecture I now run in production for anything that takes more than one agent to complete.

## What I Mean by "Agent Pipeline"

A single agent with tools is a chatbot wearing a hat. An agent pipeline is a directed graph of specialized agents, each with a narrow job, a defined input contract, and a defined output contract. Agent A researches, agent B drafts, agent C fact-checks, agent D formats. The pipeline succeeds when each handoff is verifiable, not when the model feels confident.

The mistake I made early was letting agents talk to each other in natural language and hoping the downstream agent would parse intent correctly. It won't. Not reliably. Treat every handoff like an API call.

## The Shape of a Reliable Pipeline

My current template has six stages. I'll walk through them with a concrete example: a pipeline that takes a product URL and produces a comparison table plus a short summary.

**1. Intake and normalization.** A plain Python function, not an agent. It fetches the page, strips boilerplate, extracts structured fields (title, price, specs, reviews), and writes a JSON object to a shared store. No LLM here. Deterministic parsing only. If this step fails, nothing downstream runs.

**2. Planner agent.** A small, cheap model. Its only job is to read the normalized JSON and emit a task list: which comparison attributes matter, which sources to pull for competitors, what the final output schema looks like. Output is validated against a Pydantic model. If validation fails, retry once with the error appended to the prompt. If it fails again, halt and alert.

**3. Worker agents in parallel.** Three agents run concurrently: one fetches competitor pricing, one pulls review sentiment, one extracts warranty terms. Each gets a scoped prompt with only the data it needs, and each must return a JSON object matching a schema. I cap parallelism at five workers. Beyond that, I've seen rate limits and context thrash outweigh the speed gain.

**4. Reducer agent.** Takes the three worker outputs, merges them, resolves conflicts (e.g., two sources disagree on price — it picks the most recent and flags the discrepancy), and produces a single structured record. This agent gets the most careful prompt engineering. I give it explicit conflict-resolution rules, not vague instructions to "reconcile."

**5. Validator.** Not an agent. A function that checks the merged record against hard rules: required fields present, numeric ranges sane, no null where a value is required, output schema match. If it fails, the record goes back to the reducer with the specific failure reason. Max two retries.

**6. Formatter agent.** Takes the validated record and writes the final comparison table and summary. This is the only agent allowed to be creative. Everything upstream is constrained.

## State: The Part That Actually Matters

The single biggest lesson: pass state through a typed store, never through the conversation. I use a shared dictionary-like object (in Python, a simple dataclass serialized to JSON at each step) that every agent reads from and writes to. Each agent declares which keys it reads and which it writes. No agent sees the full history. No agent sees another agent's chain-of-thought.

This sounds restrictive. It is. That's the point. When an agent has access to the full conversation, it gets confused by stale reasoning from earlier steps. Scoping inputs is what makes pipelines debuggable. When something breaks, I can replay from any step because the state at that point is a complete, serialized snapshot.

I store state in Redis with a TTL of 24 hours for in-flight runs, and I write every intermediate state to a log table in Postgres. The Postgres log is what lets me diagnose failures a week later.

## Tool Calling: Keep It Boring

Tool calls are where pipelines bleed. Three rules I follow:

- Each agent gets at most four tools. More than that and the model starts choosing wrong.
- Tool descriptions are written for the model, not for a human. I include example inputs and outputs in the description. This cut my tool-selection errors by roughly half.
- Every tool returns a structured result, never raw HTML or free text. If a tool wraps an external API, I parse and normalize before returning.

## Error Handling and Retries

I treat every agent call as potentially failing. My retry policy: on schema validation failure, retry with the error message injected. On timeout (I set a 30-second ceiling per agent call), retry once. On a second failure, the pipeline halts and a human reviews. I do not let pipelines self-heal indefinitely. Infinite retries on a broken input just burn tokens and hide bugs.

I also add a circuit breaker: if any single step fails three times across different runs within an hour, the pipeline pauses until I inspect it. This caught a subtle prompt regression last month that would otherwise have silently degraded output quality for days.

## Observability

Every run gets a trace ID. Each step logs: input hash, output hash, model used, token counts, latency, and validation result. I use Langfuse for this, but the tool matters less than the habit. The hash comparison is the underrated part — if the same input produces a different output hash across runs, that's drift, and I want to know about it.

I also sample 5% of successful runs for human review. Automation feels fine until it doesn't. The sample catches slow degradation that metrics miss.

## The Honest Limitation

Here's the trade-off I won't pretend away: this architecture is slower and more expensive than a single agent doing everything in one pass. A pipeline like the one above takes 15 to 40 seconds end to end and costs roughly 3 to 5 times more in tokens than a monolithic agent. For low-stakes, high-volume tasks, that's the wrong call. I still use single agents for classification, simple extraction, and routing. Pipelines earn their cost only when the task has multiple distinct reasoning steps, when errors are expensive, or when I need auditability. If you're building a pipeline for everything, you're overengineering.

## Where to Start

If you have an existing single-agent workflow that's flaky, don't rewrite
