# AI agent workflows

# How I Build Reliable AI Agent Workflows That Don't Break in Production

I've shipped a handful of AI agent systems over the past year, and the first three all failed the same way: they worked beautifully on a demo prompt, then collapsed the moment a real user handed them a messy, ambiguous request. The models weren't the problem. My architecture was. Here's the workflow pattern I settled on after burning several weekends debugging autonomous agents that couldn't be trusted.

## The core mistake: one giant agent

My first agent had a single prompt doing everything — parsing the user's goal, deciding which tools to call, executing those calls, formatting the output, and self-correcting. It felt elegant. It was also impossible to debug. When a step silently produced garbage, the next step cheerfully consumed that garbage and produced more garbage, and by the time the final output looked wrong, I had no idea which of the seven things the agent did was the culprit.

The fix was embarrassingly simple: split one agent into several, each with one job.

## The architecture I actually use now

I run a three-stage pipeline with a router in front. Each stage is a separate LLM call with a narrowly scoped prompt and a strict output schema.

**Stage 1 — Router.** Takes the raw user request and classifies it into one of four intents: informational, transactional, creative, or troubleshooting. It also extracts named entities (dates, product names, user IDs) into a JSON object. It never answers the question. Its only job is to hand the next stage a clean, structured packet. I use a small, fast model here — something in the 8B parameter range — because classification doesn't need a frontier model, and keeping this stage cheap matters when you're processing thousands of requests.

**Stage 2 — Planner.** Receives the structured packet from the router and produces a numbered plan of tool calls. Each step specifies the tool name, arguments, and what success looks like. The planner prompt includes the full tool catalog with parameter descriptions, plus three few-shot examples of good plans for each intent type. I found that three examples per category was the minimum that kept the plan quality stable; with one example, the agent would occasionally hallucinate tools that didn't exist.

**Stage 3 — Executor.** Takes the plan step by step. For each step, it calls the tool, checks the result against the success criteria the planner defined, and either continues, retries once with a modified argument, or aborts and returns a structured error. It never improvises a new plan mid-execution — that's the planner's job.

The separation is the whole game. When something fails, I know exactly which stage to inspect.

## The safety rails that actually matter

Agents with tool access need guardrails, but the ones I started with were useless. "Be careful and accurate" in a system prompt does nothing. What works is mechanical, not rhetorical.

**Tool allowlists per stage.** The executor can only call tools explicitly listed in its prompt. The planner can only reference tools from the catalog. Neither stage can invent a tool name — if it tries, the call fails at the validation layer before any code runs.

**Argument validation.** Every tool call passes through a schema validator (I use JSON Schema) before execution. If the LLM produces a string where a number is expected, or a missing required field, the call is rejected and the executor gets one retry with the validation error message appended to the context. This single change cut my tool-call failure rate from roughly 18% to under 4%.

**Cost caps.** Each request gets a token budget. If the executor exceeds it — usually because it's looping on a failing tool — the request terminates and returns a partial result with a clear "incomplete" flag. Before I added this, a single stuck request could eat through my monthly budget in an afternoon.

## Memory: keep it boring

I tried vector databases for agent memory early on. It was overkill for what I needed. For most workflows, a simple append-only log of the conversation and tool results, truncated to the last 6 turns, works better than semantic retrieval. The agent sees recent context clearly, there's no retrieval latency, and I don't have to debug embedding quality.

For longer-running tasks — say, a research agent that runs for several minutes — I keep a scratchpad file the agent can append notes to. It's literally a text file. The agent reads it at the start of each step and writes one or two lines per step. This beats any RAG setup I've tried for sequential, stateful tasks because the agent writes exactly what it needs to remember, in its own words, rather than relying on a retrieval system to surface the right chunk.

## Observability: log the packet, not the prompt

I log every router output, every plan, and every tool call with arguments and results. I do not log raw prompts and responses — they're noisy and hard to grep. Structured packets are clean. When a user reports a bad output, I can replay the exact packet through the pipeline and see where it diverged. I built a small replay CLI that takes a logged packet and reruns stages 2 and 3, which is how I iterate on planner and executor prompts without touching live traffic.

## The honest limitation

This architecture is slower and more expensive than a single-agent design. A request that takes one LLM call in the naive setup takes three to five in mine, plus tool calls. Latency is typically 4–8 seconds where a single agent might return in 2. For interactive chat, that's noticeable. I've accepted the trade-off because the single-agent version's failure rate made it unusable for anything real, but if you're building a low-stakes assistant where occasional nonsense is fine, the complexity isn't worth it. Start simple. Add stages only when you can point to a specific failure mode that splitting would fix.

## Where I'd start if I were doing it again

1. Build the executor first, with one tool, hand-rolled arguments, no planner. Confirm the tool works reliably.
2. Add the planner once you have more than three tools, because plan quality degrades fast beyond that.
3. Add the router only when you have genuinely different workflows for different request types.
4. Add memory only when you hit a concrete context-length wall — and start with a plain text scratchpad before reaching for a vector database.

Most agent failures I see in the wild aren't model failures. They're architecture failures — too much responsibility in one prompt, no validation between steps, no way to see what happened. Fix the plumbing first. The model will cooperate.
