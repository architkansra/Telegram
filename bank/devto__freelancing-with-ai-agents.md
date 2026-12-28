# Freelancing with AI agents

# Freelancing with AI Agents: How I Ship Client Work Faster

I added AI agents to my freelance workflow to handle the repetitive parts of client projects. Not the creative direction, not the final sign-off, but the research, drafting, and formatting that used to eat my afternoons.

Here is how I do it, what I charge, and where it still breaks.

## What I mean by an AI agent

I do not mean a chatbot I paste prompts into all day. I mean a scripted loop that takes a goal, picks a tool, acts, checks the result, and repeats until the task is done.

My stack looks like this:

- A Python script that calls an LLM API
- A headless browser for scraping or form filling
- A local vector database for client context
- A task queue so one agent does not block another

When a client sends me a brief, the agent reads it, pulls relevant past work from the database, drafts a first version, checks it against the acceptance criteria, and flags anything it cannot verify. I review the output before the client ever sees it.

## My project workflow

I run every client engagement through the same five steps.

**Step 1: Lock the deliverable before automation**

I write a one-page spec with the client. It covers input format, output format, and what "done" looks like. If I cannot define success in a sentence, I do not automate it.

Example: "Produce a 600-word blog post in Markdown, with three H2 headers, sourced from the client's documentation site, and ready for CMS upload."

**Step 2: Break the job into agent subtasks**

I split the spec into pieces an agent can own:

- Research: scrape documentation and extract key claims
- Drafting: write sections based on an outline
- Formatting: convert draft to Markdown and check word count
- QA: compare draft against the source material for hallucinations

Each subtask gets its own prompt and tool access. The research agent never writes copy. The drafting agent never browses the web.

**Step 3: Build and test on a single project**

I run the agent on one client project while doing the same work manually on a similar project. I time both.

A competitor analysis report that used to take me four hours now takes forty-five minutes of agent runtime plus fifteen minutes of my review. A product description set for fifty SKUs dropped from a full day to two hours.

**Step 4: Review before delivery**

I never send raw agent output to a client. I read every line, verify numbers, and rewrite anything that sounds generic. The agent produces a first draft; I produce the final product.

**Step 5: Adjust pricing**

I stopped charging by the hour for automated deliverables. I charge per project or per asset. If a landing page takes me two hours instead of six, I still price it based on the value to the client, not my clock.

## What I charge

- Blog post with research: $250–$400
- Product description set (25 items): $300–$500
- Competitor brief: $400–$700

My effective hourly rate on agent-assisted work is higher, but my client-facing prices stay competitive because I am not padding hours to cover manual labor.

## The honest limitation

Agents are confident when they are wrong. An agent will invent a statistic, misread a pricing table, or cite a page that does not exist. I treat every agent output as untrusted until I verify it. If I skip review, the client catches the error and I lose trust. That means automation saves time on production, but it does not remove my responsibility for quality.

## Getting started

If you want to try this, pick one repeat
