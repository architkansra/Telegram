# AI agent workflows

# How I Structure AI Agent Workflows That Actually Ship

I have built agents that demo beautifully and agents that survive a Tuesday traffic spike. The difference is rarely the model. It is the workflow around the model. After shipping a handful of these into real products, I settled on a structure I reuse almost verbatim. This post walks through it, including the part that costs me the most.

## Start with the job, not the framework

Before I open LangGraph, CrewAI, or n8n, I write one sentence: the agent takes X and produces Y, and a human would take Z minutes to do it. If I cannot fill in Z, the task is not ready to be automated. I have wasted entire weekends building an agent for a process nobody actually performed manually.

Once the job is clear, I list the failure modes I can tolerate. A customer-facing email drafter can be wrong occasionally if a human reviews it. An agent that issues refunds cannot. That tolerance number drives everything downstream, including how much verification I bolt on.

## Three layers I keep strictly separate

I used to let one prompt do planning, tool calling, and final answer synthesis. It worked in demos and fell apart in production. Now I split every workflow into three layers.

**Planning.** The model receives the user request plus a compact tool catalog and returns a structured plan: a list of steps, each with a tool name, arguments, and a success criterion. I force JSON output with a schema, not free text. A plan with seven steps that the model cannot justify gets rejected before any tool runs.

**Execution.** A thin runner executes steps in order, with retries capped at two per step and a 30-second timeout per tool call. The runner does not think. It does not improvise. If a step fails twice, the whole plan aborts and control returns to the planning layer with the error attached.

**Verification.** A separate, cheaper model checks the final artifact against the original request and a checklist of constraints. For a support reply, the checklist includes "no unverified claims about account status" and "refund amount matches computed value." If verification fails, the artifact goes back for one revision, not an infinite loop.

Separating these three turned my hardest bugs into boring ones. When something breaks, I know which layer to inspect.

## Tool design rules I refuse to bend

Tools are where agents die in production. I follow four rules.

1. **Small surface area.** A tool does one thing. `get_invoice(invoice_id)` beats `manage_billing(action, ...)`. My largest tool catalog for a single agent is eleven tools, and most agents use four to six.
2. **Typed arguments with examples.** Every parameter has a type, a description, and a concrete example in the docstring. I have measured a 40 percent drop in malformed calls just from adding examples.
3. **Idempotency.** Any tool that writes state must be safe to call twice. I add an idempotency key derived from the plan ID plus step index. Without this, retries create duplicate records, and I have cleaned those up at 2 a.m.
4. **Bounded output.** Tools return summaries, not raw payloads. A database query tool returns the top five rows plus a count, not ten thousand rows. Context window bloat from tool output is the single most common cause of degraded reasoning I see.

## Memory: what I store and what I refuse to

I keep two stores. A short-term scratchpad holds the current plan, tool results, and the verification checklist. It dies with the session. A long-term store holds user preferences, account facts, and prior successful plans as few-shot examples.

What I refuse to store: raw conversation transcripts past a rolling window of twelve messages, and any PII beyond what the job requires. Storing full transcripts made my agent confidently reference things the user never said, because the embedding search surfaced adjacent context. Trimming fixed most of it.

## Evaluation before I trust anything

I maintain a golden set of forty tasks per agent, split into happy paths, edge cases, and adversarial inputs. Every change to prompts, tools, or models runs against all forty before it ships. The harness reports three numbers: task success, tool error rate, and average tokens per task. I do not deploy if success drops below my baseline, even by one task.

Building the forty tasks takes a weekend. It has saved me from at least six regressions that unit tests would never catch, because the failures only appear in multi-step flows.

## The honest trade-off

The structure above adds latency. A three-layer workflow with verification typically runs three to five model calls where a single prompt would run one. For a synchronous user-facing request, that is often 2 to 4 seconds of added wait. I mitigate by streaming the plan and only blocking on the final artifact, and by routing simple requests through a fast path that skips planning entirely. But I will not pretend the cost is zero. If your product cannot tolerate the latency, you either accept lower reliability or move the work to a background job. I have done both on different projects, and choosing deliberately beats pretending it does not matter.

## Where I land

Agents are not magic. They are pipelines with a model in the middle. Treat them like pipelines, measure
