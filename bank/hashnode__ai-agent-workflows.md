# AI agent workflows

# How I Structure AI Agent Workflows That Actually Ship

I spent my first three months building agents that demoed beautifully and failed in production. The turning point was treating an agent not as a chatbot with tools, but as a small state machine where every transition is explicit. Here's the structure I use now, with the trade-offs spelled out.

## The three layers I always separate

**Layer 1: Perception.** The agent ingests input — a user message, a webhook payload, a file. I normalize everything into a typed `Context` object before any model call. This sounds boring, but it's where 80% of my debugging time disappeared. When I added a field for `source: "slack" | "email" | "api"` early on, I could filter behavior per channel without touching prompts.

**Layer 2: Planning.** One LLM call produces a plan, not actions. I ask for a JSON array of steps with `tool`, `args`, and `expected_output`. I validate it against a schema before execution. If validation fails, I retry once with the error message appended. Two retries means I stop and surface the plan to a human.

**Layer 3: Execution.** Each step runs through a tool dispatcher with a timeout of 15 seconds per tool and a global cap of 10 steps per run. Every tool returns a `Result<T, Error>` rather than throwing. Errors are appended to the plan as observations, and the planner gets one more shot.

## The ReAct loop I actually use

I tried pure ReAct (reason, then act, then observe, repeat) and it loops. My fix: separate planning from execution entirely. The planner commits to a sequence up front; execution only reports back. If a step fails, I don't re-plan immediately — I log the failure and continue where possible. Only after all steps do I run a "reconcile" call that compares intended vs. actual output and decides whether to retry the whole plan.

This cut my token spend by roughly 60% in my tests, because I stopped re-prompting after every single tool call.

## Tool design rules that saved me

- Every tool takes a single typed object, not positional args.
- Every tool returns structured data, never prose. If it returns HTML, I strip it to text first.
- Destructive tools (send email, delete record) require a `confirm: true` flag in their args, and I check it in code, not in the prompt.
- I cap tool output at 4,000 tokens and truncate with a marker. Long outputs silently corrupt planning.

## Memory: the honest part

I use two stores. A short-term scratchpad per run (in-memory, discarded after) and a long-term vector store keyed by user. The trade-off: long-term memory retrieval is noisy. I retrieve top-3 chunks and inject them as "context you may or may not need." When I tried top-10, accuracy dropped — the model latched onto irrelevant context. Three chunks with an explicit "ignore if unhelpful" instruction worked better for me, at the cost of missing some relevant history. I accept that trade-off.

## Evaluation

I keep a folder of 40 test cases as JSON files. Each has an input and an expected final state (not expected text — expected state). I run the suite weekly and before any prompt change. A change that breaks more than 2 cases gets reverted. This is the least glamorous part of the work and the most valuable.

## The limitation I'll admit

This architecture assumes you can afford the upfront planning call latency. For sub-second response requirements, the plan-first approach is too slow, and you're back to streaming tool calls interleaved with reasoning. I've tried both; the plan-first version is more reliable but roughly 2x the latency on the happy path. Choose based on your latency budget, not on what's trending.

## Closing

Start with the separation. Perception, planning, execution. Everything else — memory, evals, retries — attaches cleanly once those boundaries exist. The biggest mistake I made was letting the model decide structure. Structure is your job; the model's job is filling in the slots.
