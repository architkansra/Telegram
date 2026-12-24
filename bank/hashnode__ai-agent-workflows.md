# AI agent workflows

# How I Run AI Agent Workflows Without Losing Control of the Output

I've built agent pipelines that quietly saved hours and others that confidently produced garbage for a weekend before anyone noticed. The difference was never the model. It was the workflow shape.

## Start with one agent, one job

When I chain five responsibilities into a single prompt, failure becomes impossible to attribute. I split workflows into narrow agents: a planner, a retriever, a drafter, a reviewer. Each gets one tool and one output schema. The planner emits a JSON plan with at most six steps. The retriever pulls from a single vector collection, never the whole knowledge base. The drafter writes against a provided template. The reviewer checks against explicit criteria, not vibes.

Concretely, I use function calling with strict JSON schemas and reject any response that fails validation. Retries are capped at three with exponential backoff. If the third attempt fails, the task drops to a human queue instead of looping forever.

## Bound tools more tightly than prompts

Most agent failures I see are tool misuse, not reasoning errors. A search tool that can hit the entire internet will eventually hit something weird. I restrict tools to allowlisted domains, read-only database views, and sandboxed code execution. Write actions require a separate approval step with a diff preview.

I also log every tool call with inputs, outputs, latency, and token cost. That single habit cut my debugging time from days to minutes because I stopped guessing where things broke.

## Give agents less memory than you think they need

Long context windows make it tempting to dump everything into the conversation. I keep each agent's context under 8,000 tokens. For history, I pass a compressed summary of prior steps plus the current task, not the raw transcript. Raw transcripts teach the model to mimic past mistakes.

For retrieval, I re-rank results and pass only the top four chunks. More chunks rarely improve quality and usually dilute attention.

## Measure cost per completed task, not per call

Per-call metrics flatter bad workflows. I track cost per successfully completed task, including retries, human review time, and failed runs. A workflow that looks cheap per call but needs human rescue on forty percent of tasks is not cheap.

I set a hard budget per task, usually a few dollars, and kill the run when it exceeds it. That forces prompt and retrieval discipline.

## The trade-off I accept

More checkpoints mean more latency and more infrastructure. I cap at two human gates per workflow. Beyond that, friction kills adoption and people route around the system. The result is less theoretical safety but higher real-world usage, which beats a perfect workflow nobody runs.

If you want to copy one thing: validate the schema before you trust the answer. Everything else builds on that.
