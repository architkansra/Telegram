# AI agent workflows

# Building AI Agent Workflows That Actually Ship: A Field Guide

I've built roughly forty agent workflows over the last couple of years — some that saved my team hundreds of hours, others that quietly burned money until I shut them down. The difference between the two was never the model. It was always the architecture around the model.

This is what I wish someone had told me before I started wiring LLMs together and calling them agents.

## What an Agent Workflow Actually Is

A plain LLM call is a function: prompt in, text out. An agent workflow is a loop. The model observes state, decides an action, executes it through a tool, observes the result, and decides again. That loop is the entire game. Everything else — frameworks, orchestration layers, memory stores — is scaffolding around that loop.

I now design every workflow as three layers:

1. **Perception** — what information the agent can see at any moment
2. **Decision** — the model choosing what to do next, with a constrained action space
3. **Execution** — a deterministic function that carries out the chosen action

The mistake I made early on was letting the model do all three. That's where hallucinated tool calls, infinite loops, and silent failures came from. Now the model only decides. Code executes. State is explicit.

## The Tool Surface Matters More Than the Model

I've run the same workflow on three different models and gotten roughly equivalent results. I've also run the same model with badly designed tools and gotten garbage. The tool definitions are your real API.

A few rules I follow religiously:

- **Each tool does one thing.** `search_issues` and `update_issue` are separate. Never `do_issue_stuff`.
- **Parameters are typed and constrained.** Enums beat free text. `priority: ["low","medium","high","urgent"]` instead of `priority: string`.
- **Descriptions include failure modes.** "Returns empty list if no matches found; does not throw." saves you from agents retrying nonexistent errors.
- **Idempotency keys on every mutating tool.** Agents will retry. Your tools must survive retries.

I keep my tool count under twelve per agent. Past that, tool selection accuracy drops noticeably. If I need more capabilities, I split into specialist agents with a router in front.

## State and Memory: Keep It Boring

I've tried vector databases, graph stores, and episodic memory. For most workflows, a simple key-value state object passed through the loop is enough. Something like:

```json
{
  "goal": "triage incoming support tickets",
  "processed_ids": ["t_1024", "t_1027"],
  "current_ticket": "t_1031",
  "classification": null,
  "draft_response": null,
  "steps_taken": 4,
  "max_steps": 15
}
```

The `max_steps` field is non-negotiable. Every agent gets a hard step budget. When it hits the budget, it stops and escalates to a human with a summary of where it got stuck. This single field has prevented more runaway costs than anything else I've built.

Long-term memory I handle differently. Instead of stuffing conversation history into context, I write structured summaries to a database at the end of each session. Next time the agent runs, it reads the summary, not the transcript. Transcripts are noisy and expensive. Summaries are cheap and precise.

## Routing: When to Use One Agent vs. Many

My default is one agent with a bounded toolset. I split into multiple agents only when:

- The toolsets are genuinely disjoint (a coding agent and a customer-email agent share nothing)
- The context windows would collide (one workflow needs a 50-page spec, another needs a 200-row spreadsheet)
- The cost of one agent's context is clearly wasteful for the other's task

When I do split, I use a router agent that classifies the request and hands off to a specialist. The router never executes tools. It only decides who handles what. Keeping routing and execution separate prevents the router from drifting into doing the work itself.

## Evaluation: The Part Everyone Skips

I run every workflow through a golden dataset before shipping. Mine is usually 30 to 50 representative cases with expected outcomes. Not metrics — outcomes. "This ticket should be classified as billing and routed to the finance queue." Binary pass/fail.

I also log every run with the full trace: perception input, decision, tool call, result. When something breaks in production — and it will — I replay the trace against my eval set to find the regression. Without traces, debugging agent failures is guessing.

One number I track obsessively: **escalation rate**. What percentage of runs hit the step budget or explicitly defer to a human. If it's above 15%, my tooling or instructions are broken, not the model.

## The One Honest Trade-off

Agent workflows are powerful and genuinely useful. They're also expensive to run well and slow to debug. A simple LLM call with good prompt engineering solves 70% of the problems people reach for agents to solve. I've replaced more agent workflows with single calls than I've built new agents.

The honest calculus: reach for an agent when the task genuinely requires sequential decisions based on intermediate results. If you can write the steps down in advance, write them down. Hard-code them. An agent is a decision engine, not a script runner. Use it for decisions.

That's the whole thing. Start small, bound the loop, log everything, and resist the urge to make it autonomous before it's reliable. autonomy without reliability is just automated failure at scale.
