# AI agent workflows

# The AI Agent Workflow That Actually Survived Production (And the One That Didn't)

I have built two agent systems that made it past a demo. One of them is still running. The other I killed after three weeks. This post is about the difference, because I think most agent writing skips the part where things break.

## What I Mean by "Agent Workflow"

An agent workflow is a loop: an LLM decides what to do next, calls a tool, reads the result, and decides again. That is it. The magic is not in any single call. The magic, when there is any, comes from the loop having good rails around it.

I use the word "workflow" deliberately. A chatbot answers. A workflow completes. If your thing cannot fail partway through and resume, it is a chatbot wearing a trench coat.

## The Architecture I Actually Use

After burning time on frameworks, I settled on a boring four-part structure:

1. **Planner** — a single LLM call that produces a numbered plan as JSON. Not prose. JSON, because I parse it.
2. **Executor** — a loop that takes the next plan step, picks a tool, runs it, and appends the result to a scratchpad.
3. **Critic** — a separate LLM call (often a cheaper model) that checks whether the scratchpad answers the original question. If yes, stop. If no, tell the planner what is missing and replan.
4. **Budget** — a hard cap on steps, tokens, and wall-clock time. The executor cannot exceed it. This is the single most important component.

The critic is the part most tutorials omit, and it is the reason my first system felt smart while being wrong. Without a critic, an agent will confidently produce a final answer from a half-finished scratchpad.

## A Concrete Example: Issue Triage

I run this on a queue of incoming support tickets. The goal: classify each ticket, draft a reply, and either send it or escalate.

The tools available to the executor:

- `search_kb(query)` — searches an internal knowledge base
- `get_ticket(id)` — fetches full ticket thread
- `draft_reply(ticket_id, body)` — creates a draft
- `escalate(ticket_id, reason)` — routes to a human

The planner gets a prompt like: "You are triaging ticket 4821. Available tools: [list]. Return a JSON array of steps. Each step has a tool and arguments."

A typical plan comes back as:

```
[
  {"tool": "get_ticket", "args": {"id": 4821}},
  {"tool": "search_kb", "args": {"query": "refund policy annual plan"}},
  {"tool": "draft_reply", "args": {"ticket_id": 4821, "body": "..."}}
]
```

The executor runs step one, gets the ticket, appends it to the scratchpad. Runs step two, gets KB results. Then it hands the scratchpad to the critic, which asks: "Do we have enough to draft a reply?" If the KB returned nothing relevant, the critic says no, the planner gets the gap ("no KB article matched refund policy for annual plans"), and replans — usually with a broader query or an escalation.

Budget: 6 steps, 8000 tokens, 30 seconds. In practice, triage completes in 3 steps about 70% of the time. The critic triggers a replan roughly 1 in 8 tickets. Escalations happen on about 1 in 5.

## Tools I Use and Why

I am not loyal to frameworks. I have used LangGraph, CrewAI, and raw OpenAI/Anthropic function calling. My current production system uses raw function calling with a small custom loop — about 200 lines of Python. Reasons:

- **Frameworks abstract the loop, which is the part I most want to see.** When a run fails at 2am, I need to read the loop, not a framework's internals.
- **Tool definitions are just JSON schemas.** I generate them from Pydantic models. No magic.
- **State is a list of messages.** That is the whole state. Persisting it to Postgres is trivial. Resuming a failed run means loading the message list and continuing.

If you are starting fresh, I would not reach for a framework until you have built one loop by hand. You will understand your failure modes in a week that framework users hit in a month.

## The Failure Mode Nobody Warns You About

Tool descriptions. The LLM picks tools based on their descriptions, and a vague description produces confident wrong calls. My `search_kb` originally said "Search the knowledge base." The agent called it with the entire ticket body as the query, which returned garbage. I rewrote the description to: "Search the knowledge base. Pass a short keyword phrase of 3-6 words, not a full sentence. Returns up to 5 article titles and snippets." Wrong-call rate dropped from roughly 40% to under 5% on that tool.

Treat tool descriptions like API docs written for a junior developer who has never seen your system. Because that is exactly who is reading them.

## The Honest Trade-off

The critic call adds latency and cost. On my triage pipeline, it roughly doubles the LLM calls per ticket. For a low-value, high-volume task, that is real money. My trade-off was to run the critic only on tickets where the draft confidence is low — I added a self-reported confidence score to the planner output and skip the critic above 0.8. That cut critic calls by about 60% while catching the cases that actually needed checking. It is a hack, not a principle, and I will revisit it.

## One Limitation

Agents are bad at knowing when they are done being wrong. My system has no reliable way to detect that it is in a loop other than the step budget. I have seen it try the same search with slightly different phrasing four times before hitting the cap. The budget saves me, but it means some tickets get escalated that a human would have resolved in two tries. I have not solved this. If you have, I would like to hear about it.

## Closing

Start with one loop, one tool, and a step budget. Add the critic only when you have evidence you need it. Write tool descriptions like you mean it. And keep the state as a list of messages so you can always see exactly what happened.

The agent that survived is not the clever one. It is the one I can debug at 2am.
