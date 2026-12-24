# AI agent workflows

# How I Build AI Agent Workflows That Actually Ship

The first agent I ever put in front of real users did exactly what I asked it to do, and that was the problem. It drafted a reply to every inbound support email within four seconds. Half of them were wrong. Two of them promised refunds I had no authority to give. I turned it off after eleven days.

That failure taught me more than the next six months of reading about agents. An agent workflow is not a clever prompt with a loop around it. It is a small state machine with tools, a memory boundary, and a human exit ramp. This is the playbook I use now.

## What I Mean by "Agent Workflow"

A workflow, not a chatbot. The distinction matters: a chatbot answers a question; a workflow moves a piece of work from one state to another. Concretely, my reference example is an inbound support triage agent. Its job: take a raw email, decide what the customer actually wants, draft a response, and either send it (low risk) or hand it to a human (high risk). Input is an email. Output is a sent reply or an escalated ticket. Everything in between is the workflow.

The loop I build every agent around has four stages:

1. **Perceive** — gather the inputs the decision needs (the email, the customer's plan, their last three tickets).
2. **Decide** — classify intent and risk, pick an action.
3. **Act** — call a tool (draft reply, look up order, tag ticket).
4. **Verify** — check the action against a rule before it leaves the system.

Most teams skip stage four. That is where the refunds came from.

## The Build, in Order

I build these in a fixed sequence. Skipping steps is how I got burned.

**1. Write the state schema first.** Before any prompt, I define what the agent knows at each step. For the triage agent, that is: `email_text`, `customer_id`, `plan_tier`, `recent_tickets[]`, `intent`, `risk_level`, `draft_reply`, `action_taken`. If a field is not in the schema, the agent cannot use it. This single habit removed an entire class of hallucinated "facts."

**2. Define tools as functions, not descriptions.** Each tool has a strict input schema and a typed return. `lookup_order(order_id: str) -> {status, items, total}`. The model never sees raw database rows. I cap tool output at 2,000 tokens and truncate with a marker so a runaway query cannot blow the context window. I learned the 2,000 limit the hard way after one customer's ticket history ate 40,000 tokens and the agent started forgetting the original question.

**3. Write the guardrail before the prompt.** My guardrails are plain Python, not LLM calls. Rules like: never auto-send if `risk_level == "high"`; never auto-send if the draft contains a dollar amount over $50; never auto-send if the customer's plan is `enterprise`. The LLM proposes; the guardrail disposes. This is the part that feels unglamorous and is the part that keeps the system alive.

**4. Then write the prompts.** System prompt is short — under 400 tokens. It states the role, the available tools, and the output format (JSON matching the state schema). I do not stuff it with examples. Examples go in a separate few-shot block that I can swap without touching the system prompt.

**5. Add a human exit ramp.** Every action that is not auto-sent lands in a review queue with the agent's reasoning attached. The reviewer sees: intent, risk, draft, and a one-line "why." Reviewing takes about 15 seconds per ticket once the "why" is there. Without it, 90 seconds.

## The Numbers I Actually Hit

On the triage agent, after three iterations:

- Intent classification accuracy: 94% on a held-out set of 120 hand-labeled emails.
- Auto-send rate: 62% of inbound volume
