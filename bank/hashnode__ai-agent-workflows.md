# AI agent workflows

# How I Build AI Agent Workflows That Actually Ship

I've lost count of how many agent demos I've seen that look magical on a laptop and collapse the moment real users touch them. The gap isn't the model. It's the plumbing. After running agent workflows in production for a couple of years, I've settled on a small set of patterns that keep things reliable without drowning in orchestration frameworks.

Here's what I actually do.

## Start with a Single Agent Before Touching "Multi-Agent"

The biggest mistake I see is reaching for a multi-agent architecture on day one. Every handoff between agents is a place where context gets lost, prompts drift, and debugging becomes archaeological.

My rule: a single agent with good tools beats three agents talking to each other, every time, until the single agent's context window or tool set becomes genuinely unmanageable. For me that threshold tends to be around 12-15 tools or a system prompt that exceeds roughly 4,000 tokens. Below that, one agent. Above it, I start splitting.

When I do split, I don't do it by "role." I split by *data ownership*. One agent owns the database tools. Another owns external API calls. A router decides who gets the task. That keeps boundaries clean.

## The Three-Layer Stack I Use

Every workflow I ship has the same three layers:

**1. The planner.** A single LLM call that produces a structured plan. I use a JSON schema with fields for `goal`, `steps` (array of objects with `action`, `tool`, `inputs`), `success_criteria`, and `fallback`. Temperature at 0.2. No tools at this layer — just thinking.

**2. The executor.** A dumb loop that walks the plan. Each step calls a tool, feeds the result back to a fresh LLM call for interpretation, and either continues or marks the step failed. The executor has no opinions. It's a state machine.

**3. The verifier.** A separate model call (often a cheaper one) that checks the final output against `success_criteria`. I run this on roughly 80% of tasks. On the remaining 20% — tasks under a few seconds or with trivial output — I skip it for cost reasons.

This separation is the single biggest reliability win I've found. When something breaks, I can tell you whether the plan was wrong, the execution failed, or the output was bad. That triage used to take hours.

## Tool Design: Smaller Than You Think

I've found that tools with 3-5 parameters work best. Beyond 6 parameters, error rates climb noticeably — the model hallucinates arguments or omits required ones. When I need more inputs, I split into two tools or make a parameter optional with a sensible default.

Every tool returns a structured object: `{status, data, error_message}`. Never raw strings. The `error_message` field is critical — when a tool fails, the model needs to know *why* to decide whether to retry, ask for help, or abort. Raw errors like "404" give the model nothing to work with.

I also cap tool output at 2,000 tokens. Anything larger gets summarized by a quick intermediate call before reaching the main agent. Unbounded tool output is the #1 cause of context bloat I've encountered.

## Memory: Two Tiers, Not One

I use two memory layers:

- **Working memory:** the current conversation + plan state, held in context. Cleared per task.
- **Persistent memory:** a key-value store with embeddings, queried at task start. I store only *decisions and outcomes*, not transcripts. "User prefers reports in tabular format." "API X requires auth header Y." Small, durable facts.

I tried storing full conversation history as memory once. Retrieval got worse the more I added. The signal-to-noise ratio collapsed within about three weeks of real usage.

## The Retry Policy That Saved My Sanity

Three retries per tool call, with exponential backoff starting at 1 second, then 3, then 9. After that, the step is marked failed and the planner's fallback kicks in. I used to retry five times. The marginal success rate between attempt 3 and attempt 5 was under 2% — not worth the latency or cost.

For the model itself, I retry on 5xx errors and timeouts, but never on 4xx. A 400 means my request is malformed and retrying won't help.

## One Honest Limitation

Here's the trade-off I still wrestle with: this architecture is verbose. A simple task that a human would handle in two minutes can take 8-12 LLM calls and 15-30 seconds of wall time. For latency-sensitive user-facing features, that's often unacceptable. I've had to build a separate "fast path" — direct function calls with no agent loop — for the 60% of tasks that are predictable enough to handle deterministically. The agent only kicks in for the messy 40%.

That dual-track system is more code to maintain, and the boundary between "predictable enough" and "needs an agent" shifts as the product evolves. It's a real cost. But shipping a slow agent to every user was worse.

## Where to Start

If you're building your first agent workflow: one agent, three tools, a structured plan, and a verifier. Get that running end-to-end on one real task before adding anything. Most of the complexity I see in agent codebases exists to solve problems that a simpler setup wouldn't have created in the first place.

The tools will get better. The fundamentals won't change.
