# Freelancing with AI agents

# Freelancing with AI Agents: My Setup and the Trade-Off

I run a solo freelance practice. I do not have employees. What I have instead are three AI agents that handle the repetitive parts of client work while I keep the strategy, the quality checks, and the relationship management.

Here is how it works, what I charge, and where it breaks down.

## What I mean by an agent

An agent is not just a chat window where I type prompts. It is a system that takes an input, plans a sequence of steps, calls tools, and returns an output without me clicking through every turn. I use them for research, first drafts, and data formatting—never for final client deliverables without a human pass.

## The stack I actually use

I keep the tool list short. Adding more tools means more breakage.

- **CrewAI** for orchestrating multiple agents with assigned roles
- **LangChain** for connecting agents to external data sources
- **OpenAI API** and **Anthropic Claude** as the underlying models
- **n8n** for triggering agent runs when a client submits a form
- **Notion** as the client-facing project board
- **Stripe** for invoicing once the agent-verified work is complete

My monthly API spend runs between $120 and $180 depending on volume. That is the only software cost directly tied to agent execution.

## A concrete project example

A client hired me for a content audit of a 40-page website. The brief: list every page, identify outdated claims, and draft an update priority list.

Without agents, I would crawl the site manually, read each page, take notes in a spreadsheet, and write the brief. That process has taken me 20 to 25 hours in the past.

With agents, the workflow looked like this:

1. An n8n webhook received the client’s site URL and kicked off a crawl.
2. One agent scraped visible text from each page and saved it to a Notion database.
3. A second agent compared each page against the client’s current product catalog and flagged contradictions.
4. A third agent drafted a one-paragraph update recommendation per page.
5. I reviewed every flagged item and every recommendation. I deleted roughly 15 percent of the agent output as hallucinations or irrelevant flags.
6. I delivered the final spreadsheet and brief.

Total hands-on time: six hours. I billed a flat project fee of $3,000. My effective hourly rate was $500. The client paid for the outcome, not my typing speed.

## How I price agent-assisted work

I do not bill by the hour for agent-heavy projects. I bill by project phase or deliverable. If I billed hourly, I would be penalized for becoming faster.

My rate card has three tiers:

- **Strategy and review:** $200 per hour. This is client calls, final QA, and decision-making.
- **Agent-assisted production:** $120 per hour. This covers building and monitoring the agent workflows.
- **Flat project fee:** quoted per deliverable, usually 30 to 50 percent below what a manual-only freelancer would charge, but still profitable because my labor input is lower.

## One honest limitation

Agents hallucinate. They will invent statistics, misread a client’s brand voice, and confidently summarize a document they did not actually parse. I treat every agent output as a first draft that requires full human verification. I also cannot delegate client relationship management to an agent. When a client is unhappy or the scope is ambiguous, I have to step in personally. The agents save production time; they do not save me from difficult conversations.

## Getting started without over-engineering

If you want to add agents to your freel
