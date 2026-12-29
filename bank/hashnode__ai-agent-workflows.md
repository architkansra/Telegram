# AI agent workflows

# Building AI Agent Workflows That Run Without Supervision

I spent six months debugging a workflow that cost $0.47 per run because one agent kept asking another agent to summarize its own output. The loop never terminated. That was my introduction to agent workflows: they are powerful, but they fail in ways that traditional automation does not.

An agent workflow is not just a prompt chained to an API call. It is a system where one or more language models decide what to do next, use tools to act, observe the results, and then decide again. I build them when a task requires judgment between steps, not just data movement.

Here is the pattern I use, the tools I rely on, and the one trade-off I accept every time.

## The Anatomy I Repeat

Every agent workflow I deploy has five parts, even if some are implicit:

1. **Trigger**: A webhook, scheduled cron, or incoming email starts the run.
2. **Planner**: An LLM receives the goal and writes a short task list.
3. **Executor**: One or more agents pick a task, choose a tool, and run it.
4. **Memory**: A database stores prior steps so the next agent knows what happened.
5. **Router**: A final check decides whether the work is done, needs revision, or requires a human.

I do not build all five from scratch. I orchestrate them.

## A Concrete Example: Support Ticket Triage

My most stable workflow handles incoming support tickets. It runs entirely unattended during off-hours.

The trigger is a webhook from our help desk. The planner agent reads the ticket and assigns it a category: billing, technical, feature request, or spam. It then writes three subtasks: verify customer identity, pull recent order history, and draft a response.

The executor uses three tools I configured in advance:
- A CRM lookup tool that returns the last four orders and open tickets.
- A knowledge-base search tool that returns the three most relevant articles.
- A draft-composition tool that writes a reply in our brand voice.

A second agent acts as the critic. It reads the draft and checks two rules: never promise a refund, and never include a phone number we do not support. If either rule fails, it sends the draft back to the executor with a specific note. The executor rewrites once. If it fails again, the router flags the ticket for a human and stops.

The whole run takes about 90 seconds and costs roughly $0.11 in API tokens. Before this workflow, a human spent eight minutes on the same ticket.

## The Stack I Actually Use

I have tried half a dozen frameworks. The combination I keep returning to is:

- **LangGraph** for defining the agent states and edges. It makes loops explicit, which prevents the runaway conversation I mentioned earlier.
- **n8n** for the trigger and final delivery. I use it to catch the webhook and post the finished draft back to the help desk.
- **Supabase** for short-term memory. Each workflow run writes its step history to a table keyed by a run ID, so agents can query what previous steps returned.
- **OpenAI and Anthropic models**, selected by task. I use a smaller, cheaper model for the planner and critic, and a larger model only for the drafting step.

I do not use a vector database for this particular workflow. The knowledge base is small enough that keyword search with metadata filtering works better and costs nothing.

## The Honest Limitation

The trade-off I accept is non-determinism. Give the same ticket to this workflow twice, and you may get two different drafts. The planner might choose a different subtask order, or the critic might flag a phrase the first time but ignore it the second.

That makes quality assurance harder than with a standard script. I cannot write a unit test that
