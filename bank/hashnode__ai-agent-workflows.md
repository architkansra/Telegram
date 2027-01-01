# AI agent workflows

# How I Structure AI Agent Workflows

The first agent I built to process vendor invoices ran for six hours and cost $47 before I killed it. It kept re-reading the same PDF, hallucinating a missing tax ID, and spawning new sub-tasks to find it. I had given it a goal but no guardrails.

Since then, I have rebuilt that workflow three times. Each version replaced open-ended autonomy with a tighter loop: plan, act, observe, and stop. Here is the pattern I use now, with the exact tools, numbers, and trade-offs.

## The Core Loop

I treat every agent as a state machine, not a free-form chat. The cycle has four steps:

1. **Plan** — The LLM decides the next single action based on the current state.
2. **Act** — A deterministic tool executes that action (query a database, call an API, read a file).
3. **Observe** — The result is written back into state as structured text.
4. **Decide** — A router checks whether the goal is met, or whether to loop again.

If the router does not see progress after three cycles, the workflow halts and flags a human.

## Tools I Actually Use

- **Orchestration:** Python with LangGraph. I prefer explicit graph nodes over magic auto-agent loops because I can trace exactly which node failed.
- **State:** PostgreSQL. Each run gets a `run_id`, and every tool output is inserted as a row before the next LLM call. This makes replaying a failed run trivial.
- **LLM calls:** A single model endpoint with a 10-second timeout and temperature set to 0.1. Creativity is the enemy of reliable workflows.
- **Scheduling:** n8n or cron triggers the entry point; the agent itself never decides when to start.

## A Concrete Example: Invoice Intake

Here is the step sequence for an invoice-processing agent:

1. Receive PDF via webhook.
2. Extract text with a fixed OCR tool (not an LLM).
3. Agent parses vendor name, invoice number, and total amount.
4. Tool checks the vendor against an internal allow-list.
5. If matched, tool writes a draft record to the accounting system.
6. Agent summarizes the result and emails a stakeholder.

Constraints I hard-code into every run:

- **Max 5 LLM steps** per workflow. If the agent cannot finish in five decisions, it stops.
- **Max $2 cost** per run. I track token usage in state and abort if the limit is approached.
- **No write actions without confirmation.** The agent can draft records, but a separate endpoint requires a human click to commit.

## One Honest Limitation

Agents are non-deterministic. Give the same input twice, and you may get two different execution paths. That flexibility is the reason to use an agent instead of a script, but it means you cannot guarantee identical output or identical latency. I mitigate this by capping steps, logging every transition, and reserving irreversible actions for human approval.

If you need a task to produce the exact same result every time, write a script. Use an agent only when the task requires judgment between steps and you can afford the variance.
