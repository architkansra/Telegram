# Freelancing with AI agents

# How I Use AI Agents to Handle Freelance Client Work

I automate parts of my freelance workflow with AI agents. Not chatbots. Agents that can plan, search, draft, and revise without me clicking through every step.

Here is how I have it set up, what it actually does, and where it falls short.

## What I mean by an agent

A standard AI assistant waits for a prompt and gives an answer. An agent takes a goal, breaks it into subtasks, and executes them across tools. For my freelance work, that means handing off the research and first-draft phases of client projects while I stay in the loop for strategy and quality control.

## My stack

I run everything on a small virtual machine with Python as the glue language. The core pieces are:

- A large language model API for reasoning and generation
- A vector database to store client briefs and past work
- A headless browser for scraping public websites and documentation
- A task queue so multiple agents do not step on each other
- Scheduled cron jobs to trigger agents overnight

I keep prompts and tool definitions in version control. When a client project ends, I archive the agent configuration so I can reuse the structure for the next client in the same niche.

## A concrete workflow

Last month, a client needed a competitive analysis of three software products in a B2B niche I did not know well. In the past, this would have taken me a full day of reading documentation, pricing pages, and user reviews.

Instead, I gave the agent this goal:

> Research Product A, Product B, and Product C. Compare pricing tiers, API limits, and integration options. Output a Markdown table and a one-page brief.

The agent worked in four steps:

1. **Planner:** Built a task list with URLs to visit and data points to extract.
2. **Researcher:** Used the headless browser to pull pricing pages and changelogs, then stored the text in the vector database.
3. **Writer:** Drafted the comparison table and brief using only the stored sources.
4. **Reviewer:** Checked the draft against the original URLs for outdated pricing claims.

Total agent time: about 45 minutes of compute. My time: 20 minutes to set the goal and 10 minutes to edit the final draft. I delivered the brief the same morning.

## How I price this work

I do not bill by the hour for agent-assisted projects. If I did, the client would pay less because the agent works fast, and I would earn less for being efficient. I use project-based pricing instead.

I estimate the value to the client, not my labor. A competitive analysis that saves a product team two days of research is worth a fixed fee regardless of whether I wrote it in four hours or forty minutes with agent help. I typically charge the same flat rate I would for manual work, which means my effective hourly rate goes up.

For recurring clients, I maintain a small library of agent templates. A new project in the same industry might take me one hour of setup and review instead of six hours of manual research.

## The honest limitation

Agents are unreliable with source attribution. They will confidently cite a feature that existed in a beta version but was removed six months ago, or they will mix up pricing tiers from two different competitors. I never send an agent-generated draft to a client without reading every claim against the original source. The time I save on drafting gets spent on verification. For small, one-off jobs, that verification can eat most of the efficiency gain.

## What I would do differently

If I were starting over, I would begin with a single narrow task—like summarizing client intake forms—rather than trying to build an end-to-end agent for an entire project. Narrow tasks are easier to debug, and they build trust with clients before you hand off bigger
