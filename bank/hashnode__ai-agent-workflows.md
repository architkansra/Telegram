# AI agent workflows

# How I Structure AI Agent Workflows That Actually Ship Work

I have burned more tokens on agents that loop forever than I care to admit. The ones that survive share one trait: they are boring. They look less like a demo and more like a small backend service with a model bolted onto it. Here is the shape I use now.

## The three-agent split

I do not build one "do everything" agent. I build three roles:

1. **Planner** — reads the task and writes a short plan as JSON: `{"goal": "...", "steps": [...], "tools": [...]}`. No tool calls. Just decomposition.
2. **Executor** — works through the plan one step at a time, calling tools. It only ever sees the current step plus a rolling summary of completed work.
3. **Reviewer** — gets the final output and the original goal, returns `{pass: bool, issues: []}`. If it fails, the Executor retries with the issues appended.

This separation costs an extra two model calls per task, and it is worth every cent. The Planner stops the Executor from drifting; the Reviewer catches the "looks right but is wrong" failure mode that pure self-reflection misses.

## State lives outside the model

The model remembers nothing between runs. I keep state in a SQLite table with three columns: `run_id`, `step_index`, `payload` (JSON). Each tool call writes its result there before the next step begins. If a run dies at step 4 of 7, I can resume from step 4 instead of paying for steps 1–3 again. For a pipeline that touches five external APIs, that alone cut my wasted spend by roughly 60%.

## Tool contracts, not tool descriptions

Every tool has a typed schema and a strict validator. Before the Executor can call a tool, I check the arguments with a small validator (zod on the JS side, pydantic on the Python side). If args fail validation, the error goes back to the model as a normal tool result, not as an exception. The model then fixes and retries. This single change removed most of my "agent invented a parameter" incidents.

I also cap tool output. A search tool that returns 40KB of HTML is useless to the model and expensive. I truncate to 2,000 characters and append `[truncated]`. The model can ask for a specific chunk if it needs more.

## Checkpoints and human gates

Two checkpoints are non-negotiable:

- **Before any external write** (sending an email, posting, charging a card), the run pauses and writes a `pending_action` row. A human (or a separate approval agent with a different, cheaper model) must flip it to `approved`.
- **Before publishing**, the Reviewer's output is stored and shown alongside the artifact. If the Reviewer flagged anything, publish is blocked until someone reads it.

I run the approval step on a smaller, cheaper model than the Executor. Reviewing a draft is not a reasoning-heavy task, and this split keeps the cost per run near $0.06 instead of $0.20.

## A concrete shape

Here is the skeleton I copy for new workflows:

```
run/
  plan.json          # Planner output
  steps/
    01.json          # {tool, args, result, status}
    02.json
  review.json        # {pass, issues}
  artifacts/         # final outputs only
```

Each file is append-only. I never mutate a completed step file; if something changes, I write a new one with a suffix. Debugging a failed run becomes reading JSON files in order, which beats scrolling through a 40,000-token log.

## The honest trade-off

This structure is slower to build than "just give the model tools and a prompt." The first version of a new workflow takes me about half a day instead of an hour. The payoff is that it stops breaking at 3 a.m. when an API changes shape or a page returns an error I did not anticipate. If you are running one-off tasks, skip all of this and use a single agent with good tools. The moment a workflow needs to run unattended more than a few times a week, the scaffolding pays for itself.
