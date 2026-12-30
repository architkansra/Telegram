# AI agent workflows

# How I Build AI Agent Workflows That Actually Ship Work

I replaced a manual research-and-drafting process with a three-agent pipeline and cut turnaround from two days to forty minutes. The agents are not smarter than me. They are just more patient about doing the boring middle steps I kept skipping.

Here is the workflow I actually run in production, the tools I use, and the one trade-off I still have not fully solved.

## The shape of the pipeline

I split every agent task into three roles: a planner, a worker, and a critic. Keeping these separate is the single biggest quality lever I have found.

- **Planner** takes a one-sentence goal and produces a short numbered task list. I cap it at six steps. Anything longer and the worker starts hallucinating context it never asked for.
- **Worker** executes one step at a time. It has access to a tool belt: web search, a calculator, a file reader, and a small Python sandbox. It returns structured JSON, never free-form prose, so the next step can parse it reliably.
- **Critic** reviews the worker output against the original goal and either approves, requests a retry with a specific correction, or escalates to a human. I limit retries to two. Past that, I want a person looking.

The planner and critic use a stronger, slower model. The worker uses a faster, cheaper one. That split alone cut my cost per run by roughly sixty percent without hurting output quality, because the worker is doing narrow, well-specified tasks.

## The tool belt that matters

I have tried giving agents access to everything. It is a mistake. Tool overload makes selection noisy and error rates climb. My production belt has four tools:

1. **Search** with a fixed result cap of eight and a content truncation of two thousand characters per page. Without truncation, a single long article blows the context window.
2. **Calculator** for arithmetic. LLMs are still bad at multi-step math even with chain-of-thought prompting.
3. **File reader** that returns only the first three thousand tokens of any document. I handle summarization separately rather than letting the reader stream everything.
4. **Python sandbox** with no network access and a thirty-second timeout. I use it for data transforms that would take dozens of tool calls otherwise.

Every tool returns a normalized shape: `{"ok": bool, "data": ..., "error": str}`. The worker is trained to check `ok` before using `data`. That one convention eliminated most of the "confident wrong answer" failures I used to see.

## Memory without the mess

Long-running agents need memory, but dumping the full conversation into context is how you get drift and runaway costs. I keep three layers:

- **Scratchpad**: a short working note the planner updates each step. Five lines max.
- **Tool results cache**: deduplicated by query hash, valid for one run. Re-running the same search is wasteful and the cached version is actually more consistent.
- **Final artifact store**: only the finished output and a one-paragraph summary go here. Raw intermediate text never survives to the next run.

I do not use vector memory inside a single run. Retrieval adds latency and the planner already scoped the task. Vector stores earn their keep across runs, for user preferences and prior decisions, not for in-flight reasoning.

## Evaluation I trust

I do not trust vibes. Before any workflow change ships, it runs against a fixed set of fifty scenarios I curated by hand. Each scenario has a rubric with three to five checks, scored pass or fail. A change must beat the previous version on at least forty of fifty to ship.

The rubric checks things like: did the agent cite a source, did it stay within the stated budget, did it avoid claiming certainty it did not have. I score these with a small judge model using a strict prompt, then spot-check ten percent by hand. The judge is wrong sometimes, which is why the human spot-check is non-negotiable.

## The honest trade-off

The limitation I have not solved: latency. A three-agent pipeline with retries, tool calls, and a critic pass takes between ninety seconds and four minutes per run. For a human-facing product that is too slow. I accept it for back-office work where nobody is waiting on the result in real time, but I would not put this exact stack behind a chat interface without a major redesign. Faster models help, but the critic loop is the bottleneck, and removing it is what causes the quality regressions I worked so hard to avoid.

If you are starting out, build the critic last. Get the planner and worker reliable on twenty scenarios first. Adding review too early masks real problems in execution, and you will spend weeks tuning a critic that is compensating for a worker that should have been fixed directly.
