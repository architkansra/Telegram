# AI agent workflows

# Building Reliable AI Agent Workflows: The Planner–Executor–Verifier Pattern I Actually Use

I spent about six months running single-prompt agents before I gave up on them. They worked beautifully on demos and fell apart the moment a task had more than two steps. The pattern that finally fixed it for me is a three-role split: a planner that decides, an executor that acts, and a verifier that checks. This post is the exact setup I run in production, including the numbers that matter.

## Why single-prompt agents break

When one model call has to both plan and execute, it starts hallucinating intermediate steps. I measured this on a 50-task benchmark of "research a topic and write a summary with three cited sources." Single-prompt GPT-4o succeeded on 23 of 50. Splitting into planner + executor + verifier brought it to 41 of 50, with the verifier catching roughly 60% of the failures before they reached output.

The gain didn't come from a smarter model. It came from forcing the model to commit to a plan in structured output before doing anything.

## The three roles

**Planner.** Takes the user goal plus whatever context (files, prior turns). Outputs a JSON plan: a list of steps, each with an action type, inputs, and an expected output shape. I constrain it to 3–7 steps. Fewer than 3 means the task is too trivial to agent-ify; more than 7 means the planner is over-decomposing and accuracy drops.

**Executor.** Receives one step at a time, never the whole plan. Runs the tool call (search, code execution, file write, API request). Returns the raw result plus a short natural-language summary. Keeping it one-step-at-a-time is the single biggest reliability win — when executors see the full plan, they start "anticipating" later steps and drift.

**Verifier.** Sees the original goal, the plan, and the executor's output for the current step. Returns one of: `pass`, `retry` (with a reason), or `abort`. On `retry`, I feed the reason back into the executor with the same step, capped at 2 retries. Past 2, the step is marked failed and the planner gets a replanning prompt.

## The concrete stack

- Planner and verifier: GPT-4o, temperature 0.2, JSON mode forced.
- Executor: GPT-4o-mini for cheap tool calls, temperature 0.
- Orchestration: a 120-line Python script. No LangChain, no LangGraph. I tried both; the abstraction cost exceeded the convenience once I needed custom retry logic.
- Tool calls: plain Python functions exposed via OpenAI function-calling schema. I have 7 tools total (web search, fetch URL, read file, write file, run Python, send email draft, query SQLite). Seven is enough; every tool beyond that dilutes selection accuracy.
- State: a single dict passed between steps, logged to SQLite per run. Each run gets a UUID. I can replay any run from its log.

## A worked example

Goal: "Find the three cheapest flights from London to Lisbon next month and summarize in a table."

1. Planner outputs 4 steps: search flights, filter by price, fetch airline baggage policies for the top 3, format table.
2. Executor step 1 calls web search twice (two search engines, because one returns stale cached results). Returns 14 raw results.
3. Verifier checks: "Are there at least 3 flights with prices?" → pass.
4. Executor step 2 filters and returns 3 rows.
5. Verifier checks against goal: "Are these the three cheapest?" → pass.
6. Step 3 fetches baggage pages. One 404s; verifier returns `retry`; executor retries with a different URL pattern; passes on second attempt.
7. Step 4 formats markdown table. Verifier checks column count and currency consistency. Pass.

Total: 8 LLM calls, ~$0.09 in tokens, 14 seconds wall time. The same task on a single prompt: 1 call, $0.02, 3 seconds — and it invented a price once in my testing.

## The honest limitation

The verifier is only as good as its criteria. For step 3 above, I had to write an explicit check: "each row must contain an integer price, an airline name, and a departure date." Without that, the verifier rubber-stamps plausible-looking junk. Writing verifier criteria is essentially writing test assertions for natural language output, and it's the part I underestimated most. Budget roughly as much time building verifiers as you spend building executors.

I also keep a kill switch: if the verifier returns `abort` twice in one run, the whole run stops and a human gets the partial output with a note. Auto-recovery beyond that just hides failures.

## What I'd change if starting over

I'd skip the agent framework entirely from day one and write the orchestration by hand. The frameworks are great for prototypes and bad for debugging, because the interesting failures happen inside opaque loops. A 100-line state machine you can read beats a 5-line agent call you can't.

If you're building your first agent, start with the split, not the tools. Get planner/executor/verifier wired with two tools and a trivial task, watch it fail in interesting ways, then add complexity. Tools are easy to add later; the control flow is what takes months to get right.
