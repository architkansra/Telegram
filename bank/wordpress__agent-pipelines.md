# Agent pipelines

# How I Build Agent Pipelines That Run Unattended

I spent six weeks debugging a pipeline that kept hallucinating API keys. The fix wasn't better prompting. It was splitting the work into three isolated agents with hard handoffs and validation gates between them.

An agent pipeline is a sequence where one agent's output becomes the next agent's input, with each stage responsible for a single job. I run mine on a graph-based orchestration tool with a state database and container isolation. The stack I use most often is Python, LangGraph, Redis for state, and Docker for isolation.

Here is the exact structure I use:

**Stage 1: Intake agent**
Parses raw input and rejects anything missing required fields. It returns a structured object or a hard stop. This prevents garbage from reaching expensive downstream agents. In my setup, roughly 15 percent of incoming jobs die here.

**Stage 2: Execution agent**
Calls external APIs, runs code, or queries databases. I wrap every call in a retry loop with three attempts and exponential backoff. Each agent has a hard timeout of thirty seconds. If it exceeds that, the pipeline marks the job as failed and moves on rather than hanging indefinitely.

**Stage 3: Review agent**
Checks the output against a rubric. It scores confidence on a scale of zero to one. Anything below 0.7 gets flagged for human review. Everything above passes to the final output stage.

**Stage 4: Output agent**
Writes results to the destination system and logs the trace ID. I keep logs for every run so I can replay failures later.

The pipeline runs on a schedule or triggers from a webhook. Between stages, I persist state to Redis so if one agent crashes, the next run can resume from the last checkpoint instead of starting over.

One honest limitation: adding validation gates and review stages cuts the error rate significantly, but it also roughly doubles latency and increases token cost because each agent must read the full context before acting. For high-volume, low-stakes tasks, I sometimes skip the review agent entirely and accept a higher error rate in exchange for speed.

If you are building your first pipeline, start with two agents and one validation gate. Add complexity only after the happy path is stable.
