# AI agent workflows

# The Three-Agent Pattern I Actually Ship to Production

I've built a lot of single-prompt "agents" that fell over the moment a real user did something weird. The version that survives in production for me is boringly simple: three separate agents with strict contracts between them. This post is the exact shape I use, with the real failure modes included.

## What I mean by "agent workflow"

An agent workflow is a loop where a model decides what to do next, does it, observes the result, and repeats until a stop condition. The trap is giving one model all of that responsibility. In my experience, a single agent that plans, acts, and judges its own work drifts. It re-plans mid-task, second-guesses good results, and occasionally declares success on broken output.

Splitting into three roles fixes most of that. Not because three is magic, but because each role has one job and a clear handoff.

## The three roles

**Planner.** Takes the user request and produces a structured plan: a list of concrete steps, each with a tool call or a sub-task. No tool use, no execution. Output is JSON with fields `goal`, `steps[]`, and `success_criteria`. I constrain it heavily: max 7 steps, each step must name the tool it will use or mark itself as `reasoning`.

**Executor.** Walks the plan one step at a time. It has the tools. It does not replan. If a step fails, it records the error and moves to the next, or stops if the step is marked `blocking`. Its output per step is `{step_id, status, result, error}`.

**Verifier.** Reads the original request, the plan, and the executor's results. Answers one question: did we meet `success_criteria`? Returns `pass` or `fail` with a one-paragraph reason. On fail, it emits a revised plan for the planner to re-run, not a patch to the executor.

The key discipline: the verifier never fixes anything. It only judges. This sounds wasteful but it kills the drift problem.

## A concrete run

A user request like "find the three cheapest in-stock items over $50 in category X and email them a summary" runs like this:

1. Planner outputs 5 steps: query inventory API, filter, sort, format, send email.
2. Executor runs step 1, gets 412 rows back. Step 2 filters to 89. Step 3 sorts. Step 4 formats a markdown table. Step 5 sends the email.
3. Verifier checks: were there three items? Were they cheapest? Did the email send? Returns pass.

On a real workload of roughly 200 such requests per day, this pattern passes verification about 91% of the time on the first pass. The remaining 9% usually fail at step 1 (API timeout or rate limit) or step 5 (email provider rejection). The verifier catches both and the retry, capped at two retries, handles almost all of them.

## Cost and latency reality

Numbers from my setup, not universal truths: average run is 4.2 seconds end to end, about 6,800 tokens total across the three agents. At my provider's pricing that is roughly $0.003 per completed request. The verifier is cheap because its context is small and it only returns a short judgment. The planner is the expensive one because it holds the full request plus tool schemas.

If I let a single agent do all three roles, average tokens drop to about 5,100 but the pass rate on first attempt drops to around 74%, and the retry loop runs 2-3x more often. Net cost ends up higher and latency spikes. The split is worth it.

## The one trade-off I want to be honest about

This pattern is rigid. It assumes the task can be planned upfront. For open-ended exploration tasks, like "research this company and tell me if it's a good acquisition target," the planner produces a bad plan because it does not know what it will discover. I route those to a different flow: a single exploratory agent with a hard step cap of 15 and a summarizer at the end. The three-agent pattern is for tasks with a verifiable end state. If you cannot write `success_criteria` in one sentence, do not use it.

## Practical rules I follow

- Cap plan length. Seven steps is my default. Longer plans drift.
- Make the verifier's output machine-parseable. I use a JSON schema with `verdict`, `reason`, `revised_plan`. Free-text verdicts get misread by the orchestrator.
- Log every step with inputs and outputs. When something fails, the log is the only thing that matters. I keep 30 days of step-level logs per request.
- Never let the executor call the planner. The orchestrator decides when to replan. This is the rule most people break and it causes loops.
- Test the verifier separately. Feed it known-bad results and confirm it fails. If your verifier is too lenient, the whole system is useless.

## Closing thought

The biggest improvement I made was not a better model. It was giving up on one agent doing everything and accepting that the handoff cost is real but small. If you are debugging an agent that works 60% of the time, try splitting the judge out first. It is the cheapest experiment on the list.
