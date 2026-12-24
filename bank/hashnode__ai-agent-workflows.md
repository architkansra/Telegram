# AI agent workflows

# How I Built a 4-Agent Workflow That Actually Ships Work (and Where It Breaks)

I spent three weeks wiring agents together before I stopped treating them like chatbots and started treating them like a small engineering team. The difference shows up in the output. A single agent with a long prompt will happily produce a confident, well-formatted answer that is wrong in a way you only notice two days later. A pipeline of four agents, each with a narrow job and a hard contract, catches most of those failures before they reach me.

Here is the workflow I run today, what each piece does, and the one trade-off I have not solved.

## The Four Agents

**1. Planner.** Input: a one-sentence task. Output: a JSON list of subtasks with dependencies and a "done condition" for each. It does not do the work. It only decomposes. I cap it at six subtasks; beyond that the plan drifts.

**2. Researcher.** Input: one subtask plus a list of allowed sources. Output: a short brief with cited facts. No opinions, no synthesis. If it cannot find a source for a claim, it must say so.

**3. Executor.** Input: a subtask plus the researcher's brief. Output: the artifact — code, copy, a draft, a config. This is the only agent allowed to write to disk or call external APIs, and only inside a sandbox.

**4. Reviewer.** Input: the artifact plus the original done condition. Output: pass, fail, or fail-with-reason. On fail, the task loops back to the Executor with the reason attached. Three strikes and it escalates to me.

## The Contracts Matter More Than the Models

The thing that made this work was not a better model. It was making every handoff a typed object instead of free text. Planner outputs a list of `{id, task, depends_on, done_when}`. Researcher outputs `{claims: [{text, source}], gaps: []}`. Executor outputs `{artifact, assumptions}`. Reviewer outputs `{verdict, reason, next_action}`.

When I let agents pass prose to each other, they paraphrased, dropped constraints, and invented requirements. With typed handoffs, the downstream agent has nothing to misread. The cost was real: I had to write validators and reject malformed outputs, which added about 40 lines of glue code per agent. It was the best 160 lines I have written.

## The Numbers

On a typical content task — research a topic, write a 900-word post, review it — the pipeline runs in about 90 seconds and makes roughly 12 model calls. Cost lands near $0.08 per finished piece. Before this, I was doing the same job in about 40 minutes of my own time. The agents are not faster in wall-clock terms than a focused human, but they run while I am doing something else, and they do not skip the research step, which is the part I used to skip.

## The One Thing I Have Not Fixed

Compounding error. Each agent's output becomes the next agent's input, and a small hallucination early — say, the Researcher fabricates a statistic that looks plausible — can survive the Reviewer if the Reviewer only checks against the done condition and not against reality. I have mitigated this by forcing the Researcher to include a source URL for every claim and having the Reviewer reject any artifact that cites a claim without a URL. It does not eliminate the problem. It moves the failure from "confident wrong answer" to "refused to finish," which is a better place for a failure to land but still a failure.

The honest trade-off: this pipeline is slower to set up than a single prompt, costs more per task than a single call, and still needs me to read the Reviewer's escalations. It earns its keep on tasks I would otherwise procrastinate on, not on tasks I could do in five minutes. I keep a one-shot prompt around for those.
