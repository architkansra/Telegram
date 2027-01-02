# AI agent workflows

# The Agent Workflow That Stopped Breaking My Pipelines

I spent three months watching my "agent" collapse the moment a tool call returned something unexpected. The fix wasn't a smarter model. It was a boring workflow shape: plan, execute, verify, repair. Here's the exact version I run now.

## What I Mean by "Agent Workflow"

Not a chatbot with tools. A workflow where a model decides the next step, calls a tool, observes the result, and decides again. The difference matters: chatbots answer, agents act. My rule is simple: if the system can change external state (write files, hit APIs, send emails), it's an agent and it needs the four-phase loop.

## The Four-Phase Loop I Actually Use

**1. Plan.** Before any tool fires, the model writes a numbered plan as plain text. Not JSON. Not a schema. Plain text. I store it in a `plan` field and show it to the user.

Why plain text? Because I can read it. When something breaks at 2 AM, a JSON plan with seventeen nested keys is useless. A numbered list I can skim in ten seconds.

**2. Execute.** Each step runs one tool call. One. Not three in parallel "to save time." I tried parallel execution for a while and the failure modes multiplied: partial successes, ordering bugs, one tool's output feeding wrong into another. Sequential execution is slower and almost never breaks.

**3. Verify.** After each tool call, a separate prompt asks: "Did this step achieve its stated goal? Answer YES or NO plus one sentence." This is the cheapest reliability gain I've ever bought. Roughly 8% of steps fail silently without it; with it, near zero, because the NO triggers a repair.

**4. Repair.** On NO, the model gets the original plan, the failed step, and the tool output. It produces a revised single step. One retry. Not infinite loops. If repair fails, I surface to a human with full context.

## Concrete Setup

- Planner prompt: ~400 tokens, lists available tools with one-line descriptions.
- Executor: routes one tool call per step, max 12 steps per run.
- Verifier: separate small model call, ~120 tokens, forced `YES`/`NO` prefix.
- Repair: full context, max one attempt.

I cap at 12 steps because beyond that the plan drifts and the user loses the plot. If a task needs more, I split it into two runs with a handoff note.

## A Real Example: Weekly Research Digest

Input: "Summarize the top 5 papers on retrieval-augmented generation from this week's arXiv batch."

Plan (generated):
1. Fetch arXiv RAG papers from last 7 days.
2. Filter to 5 most cited or discussed.
3. Fetch abstracts.
4. Summarize each in 3 sentences.
5. Combine into digest email draft.

Execution: step 1 calls arxiv search tool. Step 2 fails because "most discussed" has no metric. Verifier says NO. Repair rewrites step 2 to "sort by citation count desc, take 5." Done. Total cost: about $0.18 in API calls, 40 seconds wall time.

Before this loop, the same task failed roughly one in four runs. Now it's closer to one in twenty, and the failure is always visible.

## The Trade-Off I Live With

Sequential execution costs time. A 12-step run that could finish in 8 seconds with parallel calls takes 25-30 seconds. For my use cases (digests, file organization, research), that's fine. For anything user-facing with latency expectations under 5 seconds, this shape doesn't fit. I've tried mitigating with streaming partial results, but honestly: if you need fast, use a single-shot pipeline with deterministic routing, not an agent.

## One Honest Limitation

The verifier is only as good as its prompt. I've seen it say YES to a step that technically completed but produced garbage output (empty search results, HTTP 200 with no data). I now add a rule: "If the tool output contains fewer than 50 characters or an empty array, answer NO." That catches most of it. Some slips through. Nothing is free.

## Takeaway

Agents don't fail because models are dumb. They fail because nobody checks the work between steps. Add the verify-and-repair phase, cap steps, keep plans readable, and you'll stop debugging phantom errors at midnight.
