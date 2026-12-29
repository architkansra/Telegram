# Freelancing with AI agents

# Freelancing with AI Agents: My Client Workflow

I charge $1,200 for a five-page marketing site. The build takes me about six hours. That includes discovery, copy, design, and QA. Three years ago, that same project took me twenty hours. The difference is not a faster keyboard. It is a team of AI agents I built to handle the repetitive parts of client work.

I do not sell "AI content." I sell outcomes, and I use agents to deliver them faster without lowering my rates.

## How I use agents

I run a small agency of one. When a client signs a contract, the work splits across four agents:

1. **Intake agent** — Reads the client brief, extracts requirements, flags missing information, and writes a scope document.
2. **Research agent** — Pulls competitor pages, summarizes audience pain points, and drafts a positioning brief.
3. **Production agent** — Generates copy, writes HTML/CSS scaffolding, and creates image prompts.
4. **QA agent** — Runs accessibility checks, validates links, scans for SEO issues, and writes a deployment summary.

I orchestrate them with n8n and LangChain, calling the OpenAI and Anthropic APIs depending on the task. Code runs on a small VPS. The whole stack costs me under $60 per month in software and API fees.

## A typical project timeline

**Hour 0:** Client sends a brief and a deposit.

**Hour 1:** The intake agent parses the email and returns a one-page scope. I review it in ten minutes and send it back for approval. Without the agent, scoping used to take me ninety minutes of back-and-forth.

**Hour 2:** The research agent analyzes three competitor URLs the client provided. It outputs a document with their headline structures, pricing models, and weak points. I spend fifteen minutes editing it.

**Hour 3:** The production agent writes homepage copy and a starter React component library based on the approved scope. I spend forty-five minutes refining the copy and styling the components.

**Hour 4:** The QA agent crawls the staging link, checks contrast ratios, validates form submissions, and produces a checklist. I fix anything it flags, usually two or three items.

**Hour 5:** I deploy to the client’s host, record a two-minute Loom walkthrough, and send the final invoice.

Total billable time: six hours. Effective rate: $200 per hour.

## Pricing strategy

I bill flat fees, never hourly. If I billed hourly, using agents would punish me financially. A project that used to take twenty hours at $100 per hour now earns $1,200 for six hours of work. The client pays for the result, not my clock time.

I tell clients upfront that I use automation to keep delivery fast. I do not disclose every tool, but I am honest about the workflow. Most clients care about the deadline and the quality, not how many prompts I wrote.

## The honest limitation

Agents are bad at taste. They can generate ten variations of a hero section, but they cannot decide which one fits the client’s brand voice. I still make every final creative call. If I let the agents run unsupervised, the work feels generic, and clients notice. The trade-off is speed versus judgment: I gain hours, but I must spend those saved hours on editing and direction.

## Getting started

If you want to add agents to your freelance work, start small:

- Pick one repetitive task you do for every client, such as summarizing briefs or formatting invoices.
- Build a single agent for that task using a tool you already know, whether that is n8n, CrewAI, AutoGen, or a simple Python script with an API key.
- Run
