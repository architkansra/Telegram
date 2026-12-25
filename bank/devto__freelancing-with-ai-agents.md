# Freelancing with AI agents

# Freelancing with AI Agents: How I Ship Client Work Using Autonomous Workflows

I started outsourcing parts of my freelance delivery to AI agents about two years ago. Not to replace my judgment, but to handle the repetitive steps that used to eat my afternoons: reading briefs, formatting drafts, and checking files against a client’s brand guidelines. Today I run a small stable of agents that handle the first pass on most projects, while I focus on strategy, quality control, and client communication.

Here is how I set it up, what I charge, and where the system breaks down.

## What I mean by an AI agent

An agent is not just a chatbot you prompt once. It is a loop that can use tools, look up information, and decide its next step without waiting for me to type another message. In my practice, an agent reads a client brief, pulls relevant context from a knowledge base, drafts a deliverable, and flags anything it is unsure about.

I treat agents like junior contractors: fast, inexpensive, and never allowed to send final work to a client without my review.

## My stack

I keep the stack boring and replaceable. If one tool changes its pricing or shuts down, I can swap it without rewriting my business.

- **Orchestration:** LangChain or CrewAI for chaining prompts and tool calls
- **Memory/context:** A vector database storing past client style guides, brand voice examples, and project templates
- **Interface:** A simple web form where clients submit briefs; the output lands in a shared folder I review
- **Cost:** I keep agent-related API and hosting costs under $50 per month

## The workflow I use for every client project

### Step 1: Define the repeatable task
I only delegate tasks that happen the same way every time. Good candidates include:
- First-draft blog posts from a client brief
- Social media caption sets based on a long-form article
- Lead qualification from intake form responses
- Formatting raw notes into a project proposal

If a task requires creative judgment I cannot codify, I do it myself.

### Step 2: Give the agent one narrow goal
I write a system prompt that looks like this:

> You are a junior copywriter for [Client Name]. Your only job is to turn the attached brief into a 600-word blog post draft. Use the client’s tone guide in the knowledge base. If the brief is missing a target audience or a primary keyword, stop and ask for clarification instead of guessing.

Narrow goals prevent the agent from wandering into work I did not ask for.

### Step 3: Connect it to client context
Before the agent writes anything, it pulls three documents from my vector database:
1. The client’s style guide
2. One example of previously approved work
3. A list of forbidden words or phrases

This context is what separates a generic draft from something that sounds like it came from my agency.

### Step 4: Set a hard stop
I never let an agent run indefinitely. I give it a maximum of five tool-calling steps per task. If it has not produced a usable draft by then, it hands off to me with a note explaining where it got stuck.

### Step 5: Human review before delivery
I open every draft, make edits, and send it under my own name. The client never knows an agent touched the first version unless I choose to tell them.

## Pricing and packaging

I price by the project, not by the hour. Agents compress my delivery time, so hourly billing would punish me for being efficient.

Example package:
- **Blog post package:** $1,200 per post
- Includes: brief review, agent-generated first draft, two rounds of revisions, final formatting
- My active time: about 90 minutes per post
