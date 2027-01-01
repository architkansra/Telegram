# Freelancing with AI agents

# Freelancing With AI Agents: A Practical Workflow

I started using AI agents to handle the repetitive parts of client work. Not to replace my judgment, but to take over the drafts, the research summaries, and the boilerplate code that used to eat my mornings. An agent, in my setup, is a system that takes a goal, breaks it into steps, and uses tools like a browser, a code interpreter, or a file system to move toward that goal without me clicking every button.

Here is how I actually use them, what I charge, and where they fall short.

## My stack

I run models locally with Ollama so client data never leaves my machine unless I explicitly send it. For browser-based tasks, I use a Playwright-driven agent that can navigate sites, fill forms, and extract tables. I track everything in Notion, and I write final deliverables in VS Code. I do not use a single “all-in-one” freelance platform; I prefer stitching together tools I control.

## The workflow

### 1. Intake and scoping

When a client sends a project brief, I paste it into an agent with a prompt that asks it to:

- List the deliverables
- Flag missing information
- Estimate hours per task
- Draft a project timeline

The agent usually returns a rough scope in under a minute. I edit it heavily. Clients pay for my judgment, not for an unedited machine output. I send the final scope as a PDF and get a deposit before any work begins.

Typical numbers: a scope document that used to take me 90 minutes now takes 20 minutes of agent drafting plus 15 minutes of my editing.

### 2. Execution

For writing projects, I feed the agent a style guide, three examples of my previous work, and the client’s source material. It drafts section by section. I never let it write a full article in one pass because the middle tends to drift in tone. I review each section, rewrite transitions, and insert my own examples.

For development work, I use the agent to generate boilerplate, write unit tests, and refactor repetitive functions. I handle the architecture, API design, and security review myself. The agent writes the code; I sign off on it.

I typically run two to three projects at once. The agent handles the first drafts while I am in client calls or doing deep review work.

### 3. Quality assurance

Before anything goes to a client, I run a manual checklist:

- Read every paragraph aloud to catch awkward phrasing
- Run code through a test suite and a linter
- Verify any statistics or quotes the agent cited
- Strip out placeholder text like “Lorem ipsum” or “insert client name here”

This review step takes roughly the same amount of time as the agent’s drafting step. I do not skip it.

### 4. Delivery

I package final files in a zip folder, upload them to the client’s preferred delivery method, and write a short summary of what changed since the last version. I keep the agent’s raw outputs in a private folder for my own reference, but I never send them to a client.

## Pricing

I charge per project, not per hour. When I started using agents, I kept my rates the same and absorbed the efficiency gain. Over time, I shifted to value-based pricing: if a project delivers a lead-generation tool or a content library, I price it based on the client’s expected return, not on how many hours I worked.

Rough range for my current work: small writing projects start at $400, website builds start at $1,500, and custom automation scripts start at $800. Your numbers will depend on your market and skill level.

## The honest limitation

Agents are confident about things they do not know. I
