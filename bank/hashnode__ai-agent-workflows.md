# AI agent workflows

# Building AI Agent Workflows That Don't Collapse in Production

I've built around a dozen agent workflows, and the same lesson keeps repeating: the model is rarely the bottleneck. The scaffolding is. A single prompt with a few tools looks magical in a notebook, then loops, invents tool arguments, and burns through your token budget the moment real users hand it messy input.

This is the workflow shape I've settled on after a lot of painful iteration. It is not the cheapest or fastest option, but it is the one I can actually debug at 2 a.m.

## The concrete example: a competitive research brief

Take a workflow that accepts a company name and produces a one-page brief with funding history, product lineup, and three likely strategic moves. Four stages, each a separate model call.

**1. Planner.** The goal goes in with a strict output schema: a JSON array of 3–6 steps. Each step names a tool, provides typed arguments, and states a success criterion in one sentence. I run this at low temperature (0.2) because I want boring, predictable plans. If the planner emits more than 6 steps, I truncate to 6 — unlimited planning is how agents wander.

**2. Executor.** Steps run sequentially, not in parallel. Each step gets one retry on failure, with the error message appended to the context so the model can correct itself. On a second failure, the step is marked skipped and execution continues. I cap the whole run at 8 tool calls total, enforced in code, not in the prompt. Prompts lie; code doesn't.

**3. Verifier.** A separate, cheaper model call reviews every extracted fact against the source snippet it came from and drops anything unsupported. In my informal tests this cut hallucinated statistics from roughly 18% to under 3%. It adds about 4 seconds and a few cents per run. I consider it non-negotiable.

**4. Reporter.** Synthesis into markdown with inline citations, hard-capped at 600 words. The cap matters: without it, reports bloat and the user stops reading.

## The numbers I actually track

- Token budget: 12,000 per run, enforced with a running counter
- Cost: roughly $0.14–$0.30 per brief depending on which model handles planning
- Latency: 25–45 seconds end to end
- Tool call limit: 8, hard-coded
- Retry limit: 1 per step

## The trade-off I chose deliberately

Sequential execution is slow. Parallel tool calls, which several SDKs now support, would cut latency by around 40%. I tested it and the debugging experience was awful — when three calls fail together, attributing which one poisoned the final output took longer than the time I saved. For anything a client sees, I keep it sequential. For internal batch jobs where correctness matters less than throughput, parallel is fine.

## The honest limitation

These workflows still fall apart on tasks requiring judgment across more than about 10 sources. The model loses the thread, contradictions go unflagged, and the verifier can't catch what it never sees. My rule: if the scope exceeds 8–10 sources, I split the job into smaller runs with a human in the loop, or I don't promise it at all.

## What I'd tell you to do first

Pick one workflow. Instrument it with a run ID, token counter, and per-step
