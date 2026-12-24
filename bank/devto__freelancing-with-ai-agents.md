# Freelancing with AI agents

# How I Freelance Using AI Agents

I stopped billing by the hour for a specific kind of work. The shift happened when I started shipping AI agents that handle parts of client delivery without me sitting at the keyboard for every step. I now run a small freelance practice where agents do intake, research, drafting, and basic QA, while I handle architecture, edge cases, and final sign-off.

Here is how it works, what I charge, and where it breaks.

## What I mean by an agent

An agent is not just a chatbot. It is a system that takes a goal, breaks it into subtasks, decides which tools to call, and loops until the goal is met or it hands off to me. I build mine with a combination of n8n or Make for orchestration, LangChain or CrewAI for agent logic, and either OpenAI or Anthropic models for reasoning. I connect them to Notion, Slack, Google Drive, and Stripe through API nodes.

## My standard delivery workflow

I use a four-step pattern for most client projects.

**Step 1: Intake agent.** When a client fills out a Typeform, an agent parses the response, extracts requirements, and writes a short project brief into Notion. It flags missing information and sends a Slack message to the client if something is unclear. This replaced a 30-minute discovery call and a manual brief document.

**Step 2: Research agent.** For technical writing or code audits, an agent crawls provided documentation, summarizes API endpoints, and drafts a comparison table. I review the output and correct any hallucinated parameters before moving on.

**Step 3: Drafting agent.** A second agent takes the brief and research summary and produces a first draft—whether that is a React component, a landing page, or a technical whitepaper. I treat this as a rough draft, not final deliverable.

**Step 4: QA agent.** A third agent checks the draft against the original requirements, runs a linter if it is code, and highlights sections where it is uncertain. I spend my time reviewing those flags instead of reading every line.

## What I charge

I used to quote $4,000 for a two-week custom automation build. Now I quote $1,500 flat for an agent setup that delivers the same outcome in about six hours of my time, spread across setup, review, and handoff. I keep three retainer clients at $800 per month each, where I monitor agent logs, tweak prompts, and handle the exceptions the agents cannot resolve.

My margin comes from not selling my hours. I sell the outcome, and the agent does the repetitive labor between my review checkpoints.

## The honest limitation

Agents fail silently. A drafting agent can invent a feature that does not exist, or a research agent can cite a deprecated API endpoint. Because the work looks complete at a glance, the risk is that I ship something wrong if I do not manually verify the output. I now treat every agent result as untrusted until I review it, which means the time savings are real but smaller than they first appear.

## How I start with a new client

1. Identify one repeatable task in their workflow that follows clear rules.
2. Build a minimal agent that handles only that task, with a mandatory human approval step.
3. Run it for two weeks while I review every output.
4. Remove the approval step only for the subtasks the agent gets right consistently.
5. Add the next subtask only after the first one is stable.

I do not try to automate the whole client relationship. I automate the boring middle, keep the client-facing judgment, and charge for the result.

If you are freelancing, start with one agent and one client. The rest follows from there.
