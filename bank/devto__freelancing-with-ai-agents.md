# Freelancing with AI agents

# How I Run a Solo Freelance Business With AI Agents (and Where It Still Breaks)

I'm a solo full-stack consultant, and roughly half of my billable workflow now runs through AI agents rather than through me typing everything by hand. My tooling costs about $45 per month, and I get back around ten hours a week. This is not a "10x productivity" story. It is a story about moving specific, repeatable work off my plate while keeping the parts that actually require judgment.

## What I mean by "agent" versus "chatbot"

A chatbot answers a question. An agent takes a goal, picks tools, runs a loop, and stops when it has produced something checkable. The difference matters because a chatbot makes you the orchestrator on every step. An agent does the orchestration for one bounded task, then hands back a result I can review.

My rule of thumb: if I would otherwise copy-paste between three tabs to finish the task, it is a candidate for an agent.

## The three agents I actually use

I run three agents, each scoped to one stage of a project.

**1. Intake agent.** It reads a client email thread, extracts goals, constraints, and deadlines, and writes a structured brief into a Notion database I already use. Cost: about two cents per email. Before this, I spent thirty to forty minutes per new lead turning messy threads into something I could scope against.

**2. Research agent.** Given a brief, it pulls relevant documentation, summarizes the parts that matter for the stack I am working in, and drafts an implementation outline. On a typical project this saves me roughly three hours of reading and note-taking. I still read the outline top to bottom before I start coding, because the agent sometimes overweights a library it found early in the search.

**3. Delivery agent.** This one generates boilerplate: CRUD endpoints, test scaffolding, migration drafts, and README sections. It runs against a template repo I maintain, so its output lands in a shape I already know how to review. It does not touch anything client-facing without me running the tests and reading the diff.

## My stack and what it costs

- Claude Pro at $20 per month for drafting and review work
- API budget of roughly $25 per month feeding the three agents
- n8n self-hosted on a $5 VPS for orchestration and scheduling
- GitHub and Notion, which I already paid for

I did not buy a new platform for this. The agents plug into tools I already had. That kept the experiment cheap enough that a bad week did not feel like a loss.

## How I price the time I save

I do not discount my rates because an agent did part of the work. Clients pay for an outcome and for my judgment on that outcome. What changed is my capacity: I went from billing about twenty-five hours a week to about thirty-five, without working more evenings. My rate moved from $65 to $90 per hour over the same period, because I could take on slightly larger scopes with the same delivery dates.

The honest framing
