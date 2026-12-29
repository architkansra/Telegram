# Freelancing with AI agents

# Freelancing with AI Agents: My Workflow and Pricing

I landed my first five-figure freelance contract using a team of AI agents instead of hiring subcontractors. The client paid for deliverables, not hours, and they never knew that most of the production happened through automated loops rather than manual copy-pasting. Here is how I set it up, what I charge, and where it breaks down.

## What I mean by an AI agent

To me, an agent is not just a chatbot. It is a large language model connected to tools, given a specific role, and allowed to chain steps without me approving every click. One agent researches, another outlines, another drafts, and a fourth reviews. I act as the editor-in-chief who signs off at the end.

## My stack

I run everything on a $20 per month virtual private server. The core pieces are:

- **CrewAI** for orchestrating multiple agents and passing context between them
- **LangChain** for connecting agents to document loaders and APIs
- **Anthropic Claude** for writing and editing tasks
- **OpenAI GPT models** for code generation and structured data extraction
- **n8n** for triggering workflows when a client drops a brief into a shared folder or database
- **Notion** as the client-facing intake and delivery board

I do not use a no-code wrapper that hides the prompts. I write the agent configurations in Python so I can adjust temperature, token limits, and tool access per client.

## A concrete client workflow

One of my recurring clients is a SaaS company that needs twelve long-form articles per month. Before agents, I wrote each one from scratch. Now the pipeline looks like this:

1. The client uploads a content brief to a Notion database.
2. n8n watches that database and triggers a Python script when a new entry appears.
3. A research agent reads the brief, searches provided URLs, and outputs a source summary with citations.
4. An outline agent turns that summary into a detailed article structure based on the client’s style guide.
5. A draft agent writes the full article, section by section, pulling references from the research output.
6. A review agent checks the draft against the style guide, flags unsupported claims, and suggests cuts.
7. I read the final output, make edits, and move the Notion item to "Ready for Client."

The full loop runs in about eight minutes per article. I used to spend three hours on each piece manually.

## Pricing and positioning

I charge flat fees per deliverable, never hourly. For this client, I charge $400 per article. That is the same rate I charged before I used agents. What changed is my effective hourly rate. At three hours per article, I was earning roughly $130 per hour. At eight minutes of machine time plus twenty minutes of my review, I am earning roughly $1,000 per hour.

I spend about ten hours up front per new client building their prompt library, style guide, and agent roles. After that, maintenance is one to two hours per month, usually adjusting prompts when the client shifts their positioning.

I position myself to clients as a content operations partner, not as an AI prompt writer. They buy finished articles. How I produce them is my infrastructure.

## The honest limitation

Agents still hallucinate facts and lose the thread on long chains. I once had a research agent invent a customer statistic that looked perfectly formatted but had no source. Because I bill per deliverable and the client owns the final published piece, I am the one liable for errors. I never let an agent publish directly. A human must read every output before it reaches a client.

## Why this scales

The marginal cost of the thirteenth article is nearly zero. The fixed cost is the time I spend
