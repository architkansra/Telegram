# AI agent workflows

# Building AI Agent Workflows That Survive Contact With Reality

I spent six weeks last year trying to get a single agent to reliably triage customer support tickets without a human in the loop. It worked in demos. It failed in production. The reason it failed had nothing to do with the model and everything to do with the workflow around it.

This is what I learned about building agent workflows that hold up.

## What "agent workflow" actually means to me

An agent workflow is a system where a language model decides what to do next, uses tools to do it, observes the result, and decides again. The workflow is the scaffolding: which tools exist, how state moves between steps, where humans can intervene, and what happens when something goes wrong.

The model is maybe 20% of the work. The scaffolding is the rest.

## The workflow I built, concretely

The support triage agent had four steps:

1. Read the ticket.
2. Classify it into one of twelve categories.
3. Pull relevant context (account history, prior tickets, knowledge base articles).
4. Draft a response or escalate.

Tools available to the agent: a ticket search API, a customer data API, a knowledge base search, and a draft-reply endpoint. Max four tool calls per ticket. Budget of 8,000 tokens per run.

Early version: one prompt, one agent, all steps in sequence. It classified correctly about 70% of the time and hallucinated context in roughly 15% of runs. Unacceptable for anything customer-facing.

## Where I changed the design

**Split the agent into two roles.** A "planner" that decides which tools to call and a "writer" that drafts the final response. The planner never sees raw ticket text it doesn't need. This alone cut hallucinations by about half.

**Added a deterministic classifier before the agent.** A simple regex + keyword router handles 60% of tickets (password resets, billing duplicates, known outage patterns) before the agent even wakes up. The agent only sees the messy 40%.

**Capped tool calls hard.** Four tools max. If the agent burns all four without reaching a conclusion, it escalates to a human instead of guessing. This was the single biggest reliability improvement.

**Added an eval harness with 200 labeled tickets.** I run it on every prompt change. Accuracy went from 70% to 84% over three weeks, then plateaued. I stopped there because the remaining 16% were genuinely ambiguous cases that humans also disagreed on.

## The honest limitation

Agents are bad at knowing when they're wrong. Mine would confidently draft a response to a ticket it had misunderstood, and nothing in the workflow flagged the uncertainty. I added a self-assessment step where the agent rates its own confidence from 1-5, and anything below 4 escalates. This catches about 70% of bad outputs. The other 30% still slip through, and I have no clean fix for that. Confidence scores from models are themselves unreliable, so I'm essentially using one uncertain signal to filter another.

If you need near-zero error rates, agents alone won't get you there. Keep a human in the review loop for anything with real consequences.

## Practical advice if you're starting

- Start with the tools, not the prompt. Write the tool definitions first. If a tool can't be described clearly in one sentence, the agent won't use it correctly.
- Log every run. Every tool call, every observation, every decision. You will need these logs to debug failures you can't reproduce.
- Measure one thing. I picked "correct triage decision." Not "user satisfaction," not "time saved." One metric keeps you honest.
- Budget tokens explicitly. An agent with no budget will loop forever on edge cases.

## Closing thought

The agents that work in production aren't the smartest ones. They're the ones with the tightest constraints: fewest tools, shortest chains, clearest escalation paths, and humans at the right boundaries. intelligence is cheap now. Reliability is still expensive.
