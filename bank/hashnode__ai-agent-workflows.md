# AI agent workflows

# How I Actually Build Reliable AI Agent Workflows (After Breaking Them in Production)

I spent three months last year watching a "smart" agent loop itself into infinity, retrying the same tool call 400 times before my API bill taught me a lesson. Since then I have rebuilt the same workflow four times, and the version running now has handled over 12,000 real tasks with a 94% completion rate. Here is exactly how I structure it, what I measure, and the one trade-off I still have not solved.

## What I Mean by an Agent Workflow

For me, an agent workflow is not a chatbot. It is a system where a model decides which tool to call, reads the result, decides again, and stops only when it has produced a verifiable outcome. The key word is *verifiable*. If the outcome cannot be checked by code, I do not let the agent declare success.

My current stack is boring on purpose: Python 3.11, OpenAI function calling for routing decisions, a Postgres queue for state, and small focused tools behind a single gateway. No framework magic at the orchestration layer. I tried LangGraph for two weeks and liked the graph model, but debugging a suspended node at 2 a.m. convinced me to keep control flow in plain code.

## The Four Layers I Separate

Every workflow I ship has four layers, and I refuse to let them bleed into each other.

**1. Intent and routing.** A small, cheap model (I use a fast tier) reads the user request and picks a workflow template. It never executes tools. Its entire job is classification into one of six buckets I have defined: research, write, transform, schedule, monitor, escalate. If confidence is below 0.7, it escalates to a human queue instead of guessing.

**2. Planning.** A stronger model takes the chosen template and produces a numbered plan with explicit tool names and expected outputs. I force structured JSON output with a schema. Plans longer than eight steps get rejected and re-planned, because in my logs, plans beyond eight steps fail at roughly 3x the rate.

**3. Execution.** A dumb loop runs the plan. Each step calls one tool, validates the result against a schema, and appends a summary to a running context. The loop has a hard cap of twelve tool calls per task. That number came from measuring 400 tasks: the success rate peaked at ten to twelve calls and collapsed after fifteen.

**4. Verification.** A separate model, with no access to the planning context, checks the final artifact against the original request. It returns pass or fail with a one-sentence reason. Failed tasks go back to planning with the reason attached, up to two retries.

## The Tool Gateway (The Part That Actually Matters)

The biggest reliability gain came from putting every tool behind one gateway. The gateway does three things:

- Validates arguments with Pydantic before the tool runs.
- Enforces a per-tool timeout (default 8 seconds, 30 for anything hitting the network).
- Returns errors as structured JSON with an `error_type` field, never as free text.

When the agent sees `{"error_type": "rate_limit", "retry_after": 2}` it can reason about retrying. When it sees a stack trace, it hallucinates. This single change dropped my failure rate from 31% to 9%.

## State and Idempotency

Every task gets a UUID at intake. Every tool call is logged with that UUID, the step number, and a hash of inputs. If a worker dies mid-task, another worker can resume from the last completed step because each step writes its output to Postgres before the next one starts.

I learned this the expensive way: a deploy restarted a worker during a 40-step document analysis, and the task reran from scratch, producing duplicate rows in downstream systems. Now every side-effecting tool checks the idempotency key before acting.

## What I Measure

I track four numbers per week:

- Completion rate (target 93%, current 94%).
- Median tool calls per task (target under 9, current 7.2).
- Retry rate (target under 15%, current 11%).
- Cost per completed task (current $0.034).

I do not measure "quality" directly. Instead I sample 30 completed tasks weekly and manually grade them pass/fail. That manual sample has caught three regressions that automated metrics missed, including a subtle case where the agent produced correct-looking summaries that dropped a key constraint.

## The Honest Limitation

Here is the trade-off I have not solved: latency. My median task takes 18 seconds end to end because of the verification layer and the retry logic. For user-facing features that is too slow. I have two paths I have not committed to: dropping verification for low-stakes tasks (risky), or running verification asynchronously and showing a "pending review" state (adds UX complexity). I am leaning toward the second, but I have not shipped it yet.

## If You Are Starting Today

Start with one workflow, not a framework. Write the tool gateway first. Cap tool calls hard. Add verification only after you have 50 real tasks to learn from. And log everything with an idempotency key from day one. The agent will break in ways you cannot predict; the logs are the only thing that will let you reconstruct why.
