# AI agent workflows

# How I Built a Multi-Agent Workflow That Actually Ships Work

Six months into experimenting with AI agents, I realized the problem wasn't the models. It was the orchestration. A single agent with a big prompt could reason well but couldn't reliably complete anything that required more than three steps without drifting off course. The fix wasn't a smarter model. It was splitting the work across specialized agents with explicit handoffs.

Here's the architecture that finally worked for me, built on Claude's API with a thin Python orchestrator.

## The Pattern: Planner, Executor, Verifier

I stopped asking one agent to do everything. Instead, I run three agents in sequence:

**Planner** takes the raw task and produces a numbered plan. It never writes code or content. Its only job is decomposition. I give it a system prompt like: "You break tasks into 3-7 concrete steps. Each step must be verifiable. Output JSON with step number, action, and success criteria."

**Executor** receives one step at a time, not the whole plan. This is critical. When I tried passing the full plan, the executor would start optimizing for step 5 before finishing step 1. One step per call keeps it focused.

**Verifier** checks the executor's output against the success criteria from the plan. If it fails, the verifier sends back a specific error message (not the whole plan again) and the executor retries with that feedback. I cap retries at 3 before escalating to me.

## The Numbers That Made This Worth Building

On a typical content pipeline (research → draft → edit → format), my old single-agent approach had a 40% completion rate without human intervention. The multi-agent setup hits about 75%. That's not perfect, but it means I intervene on 1 in 4 tasks instead of 3 in 5.

Token cost went up roughly 2.3x. I'm spending about $14 per completed task on average versus $6 before. But the time I spend babysitting dropped from roughly 45 minutes per task to 8 minutes. The math works out for me, but it might not for you if your tasks are shorter or simpler.

## The Orchestrator Code

The core loop is simple. Here's the skeleton I use:

```python
def run_task(task):
    plan = planner(task)
    results = []
    for step in plan:
        attempts = 0
        while attempts < 3:
            output = executor(step, context=results)
            verdict = verifier(output, step["criteria"])
            if verdict["pass"]:
                results.append(output)
                break
            else:
                step["feedback"] = verdict["error"]
                attempts += 1
        else:
            raise HumanNeeded(step, results)
    return results
```

The `HumanNeeded` exception is the safety valve. When I built this, I initially tried to handle all failure cases automatically. That was a mistake. Some tasks genuinely need a human judgment call, and the system is better at knowing when to stop than I expected.

## Three Things I Learned the Hard Way

**1. Context window management matters more than model choice.** I was using Claude 3.5 Sonnet for all three agents and getting decent results. When I upgraded the executor to Claude 3 Opus, quality barely improved. But when I switched the planner to a smaller model (Haiku) and gave the executor a cleaner, smaller context, results improved noticeably. The bottleneck was noise, not intelligence.

**2. The verifier is the hardest agent to prompt correctly.** Too strict and it rejects good work. Too lenient and it rubber-stamps garbage. I spent more time iterating on the verifier prompt than on the other two combined. What finally worked was asking it to output a confidence score (1-10) and a specific failure reason. I only pass work at score 8 or above.

**3. Logging is not optional.** On my first version, I didn't log intermediate outputs. When a task failed at step 4, I had no idea what went wrong at steps 1-3. Now I log every agent call with inputs, outputs, and token counts. The debug time I saved paid for the logging infrastructure in the first week.

## The Honest Trade-Off

The limitation I can't engineer around: latency. A three-agent pipeline with retries means a single task can take 90-120 seconds even when nothing fails. For interactive use cases (chatbots, real-time assistance), this is too slow. I only use this pattern for asynchronous work—content generation, code refactoring, data processing—where the user isn't waiting.

If you need real-time responses, you'll need a different approach. I've experimented with streaming partial results, but the quality drop is significant. The agents need to see complete context before they can verify anything.

## Getting Started

If you want to try this yourself:

1. Start with one agent and a clear task. Don't jump to three agents.
2. Add a verifier second. Even a simple "does this meet the criteria?" check catches 60% of failures.
3. Add the planner last, once you understand what decomposition patterns work for your tasks.
4. Set your retry cap at 2 or 3. Higher than that and you're paying tokens for diminishing returns.
5. Build the logging before you need it, not after.

The whole orchestrator is about 200 lines of Python. The hard part isn't the code. It's writing prompts that produce reliably parseable JSON outputs. Budget time for that.
