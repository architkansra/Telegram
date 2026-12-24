# Freelancing with AI agents

# Freelancing with AI Agents: How I Ship Client Work

I built a lead-scoring agent for a logistics client using Python, LangGraph, and the Anthropic API. The client needed to rank inbound form submissions by conversion potential. Without agents, I would have spent two days writing scraping rules, normalization logic, and scoring heuristics. With agents, I delivered a working prototype in four hours and billed a flat project fee of $1,800.

Here is how I use AI agents in freelance client work, the exact stack I run, and where the system breaks down.

## What I mean by an AI agent

I do not mean a chatbot that answers questions. I mean an autonomous loop that takes a goal, breaks it into subtasks, calls tools, checks its own output, and repeats until the task is done or it hits a limit. In my freelance work, an agent usually handles one bounded piece of a larger project: researching competitors, scaffolding a Next.js page, auditing CSS for accessibility issues, or converting a Figma export into Tailwind components.

## My stack

- **Orchestration:** LangGraph (Python) for stateful multi-agent workflows
- **Models:** Anthropic Claude for reasoning and code, OpenAI GPT for structured JSON extraction
- **Tools:** Serper.dev for web search, Supabase for client data storage, GitHub CLI for repo operations
- **Execution environment:** Docker containers so agents never touch my host machine or production credentials
- **Version control:** Every agent-generated change lands on a feature branch, never directly on main

## A typical project flow

### 1. Scope the boundary

I write a one-paragraph contract for the agent. Example: "Audit all public pages on the client site. Find images missing alt text, links returning 404, and heading levels that skip more than one rank. Output a CSV with URL, issue type, and severity."

I do not give the agent open-ended access. It gets read-only access to the staging site and write access only to a dedicated output folder.

### 2. Feed it context

Before the agent runs, I inject project-specific context:
- The client’s brand voice document
- The last three style-guide PDFs
- A sitemap.xml
- Relevant API documentation

I paste this into a context file the agent reads at startup. Without this, agents generate generic output that sounds like it came from a template.

### 3. Run in a sandbox

I spin up a Docker container with the project repo, install dependencies, and give the agent a shell tool with read-only permissions on source files and write permissions on a `reports/` directory. I run the agent, watch the logs, and intervene only if it gets stuck in a loop.

### 4. Review the diff, not the summary

Agents are confident and wrong. I never accept an agent’s summary of its own work. I open the actual files it changed and read the diff line by line. If an agent wrote a Python script, I run it against test data. If it wrote frontend code, I open it in a browser and click through every state.

### 5. Deliver with a changelog

I send the client the deliverable plus a short changelog: what the agent did, what I verified, and what still needs manual review. I charge for the outcome, not the hours saved.

## Real numbers from my workflow

A competitor-research brief that used to take me six hours of manual browsing and note-taking now takes forty-five minutes of agent runtime plus fifteen minutes of my review. I bill it as a half-day discovery fee.

A landing-page build that required two days of copying Figma tokens into CSS now takes one morning of agent-assisted component generation and one afternoon of polish. I have taken on three
