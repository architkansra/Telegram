# Freelancing with AI agents

# Freelancing with AI Agents: My Workflow and the Trade-Offs

I billed $4,200 for a project that took me 18 hours. Six of those hours were spent talking to clients. The other twelve were spent reviewing work an AI agent did in about forty minutes. That is the math that changed how I freelance.

When I say AI agent, I mean an LLM inside a loop that can take actions, not just a chat window that answers questions. It can read a client brief, pull data from an API, draft a document, and push it to a folder without me clicking a button between each step. I use this for repeatable freelance work: SEO briefs, boilerplate code scaffolding, lead-list enrichment, and basic content repackaging.

## My actual stack

I keep the stack boring so I spend time on client work, not tool maintenance.

- **Cursor** for writing and refactoring the agent logic
- **n8n** for orchestrating triggers and moving data between apps
- **Python** on a $5 VPS for the heavy lifting that n8n cannot handle cleanly
- **Notion** as the client-facing delivery board where finished work lands

A recent build involved a content-briefing agent. The client pays me to analyze competitor pages and produce a structured outline. The agent takes a list of URLs, extracts headings and word counts, clusters them by intent, and writes a first draft of the brief. I review it, adjust the tone, and deliver it. The agent handles roughly 70 percent of the research and drafting. I handle the final 30 percent and the client relationship.

## How I price it

I stopped charging purely by the hour for agent-assisted work. If a task used to take ten hours and now takes two, billing hourly punishes me for getting faster. Instead, I charge flat project fees based on the value to the client.

For example:
- SEO content brief: $800 flat
- Lead list of 500 enriched contacts: $1,200 flat
- Starter code scaffold for a SaaS MVP: $2,500 flat

The client pays for the outcome. My margin comes from the gap between the flat fee and the time the agent saves me.

## The honest limitation

The agent hallucinates sources. It will cite a statistic that does not exist or attribute a quote to the wrong company. I have sent one deliverable with a fake citation and had a client catch it. It damaged trust and cost me a follow-up contract. Because of that, I never let an agent send work directly to a client. Every output goes through a human review pass where I verify links, numbers, and names. That review step is non-negotiable, and it is the main reason I cannot fully automate my freelance delivery.

## How to start

Pick one task you do for clients at least twice a month. Map the exact steps: input, research, drafting, formatting, delivery. Identify which steps are deterministic and which require judgment. Build the agent for the deterministic steps only. Keep the judgment steps for yourself.

Run it on a dummy project first. Compare the agent output to what you would have produced manually. If it is 80 percent there, deploy it on a real client with disclosure. I tell clients I use automation to speed up research and drafting, and that I personally review everything before delivery. No client has objected to that.

Freelancing with agents is not about replacing yourself. It is about raising your effective rate by removing the repetitive work that clients do not want to pay for anyway. The skill is still knowing what good work looks like. The agent just gets you to the first draft faster.
