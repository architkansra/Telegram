# AI agent workflows

# Building Reliable AI Agent Workflows: A Step-by-Step Guide

The first agent I built sent 47 API calls to summarize a single blog post. It looped for eight minutes, burned through roughly $3.20 in tokens, and returned a paragraph that missed the main point. I had confused "agentic" with "unbounded." After rebuilding that same workflow three times, I learned that useful AI agent workflows are not about giving a model infinite tools. They are about giving it a tight loop, hard limits, and a way to know when to stop.

Here is how I design and run agent workflows in production, with the specific tools, numbers, and trade-offs I have encountered.

## What an agent workflow actually is

A standard LLM call is linear: input goes in, output comes out. An agent workflow is cyclical. The model receives a goal, chooses a tool, executes it, reads the result, and decides whether to call another tool or finish. That loop repeats until a completion condition is met.

I think of it as five parts:

1. **Trigger** — a webhook, a scheduled cron job, a new row in a database, or a user message.
2. **Planner** — an LLM with a system prompt that lists available tools and their signatures. I run this at temperature 0.1 or 0.2 so it picks tools consistently.
3. **Executor** — code that runs the chosen tool. This can be a Python function, an HTTP request, a database query, or a browser automation step.
4. **Memory** — short-term context (the last 5 to 8 turns) plus optional long-term retrieval from a vector store.
5. **Evaluator** — a hard rule or a second LLM call that checks if the goal is satisfied. If not, the loop continues.

## The workflow I use most often

I run an inbound lead research agent. When a new lead is added to a spreadsheet, the agent finds public information, scores the fit, and drafts a first-touch email.

Here is the exact sequence:

**Step 1: Query generation.**  
The planner receives the lead's company name and domain. It generates three search queries, such as `"{company} funding"` and `"{company} leadership team"`. I cap this at three queries to control cost.

**Step 2: Search.**  
I send the queries to a search API (I have used Serper.dev and Tavily). I request five results per query, giving me a maximum of 15 candidate URLs.

**Step 3: Fetch and filter.**  
A headless browser (Playwright) loads the top three URLs by relevance. Each page has a 15-second timeout. If a page does not load, the agent skips it and moves to the next URL rather than retrying endlessly.

**Step 4: Extract and summarize.**  
I send the cleaned page text to a completion model with a strict prompt: extract funding stage, headcount, recent product launches, and tech stack. Output is capped at 800 tokens. Temperature is 0.3.

**Step 5: Score and draft.**  
A second LLM call compares the extracted facts against my ideal customer profile and returns a score from 1 to 10, plus a 100-word email draft. If the score is below 6, the agent writes "not a fit" to the spreadsheet and stops.

**Step 6: Write back.**  
The final result, score, and draft are written to the spreadsheet row that triggered the run. A Slack message goes to the sales channel only if the score is 8 or higher.

## Guardrails I never skip

Without boundaries, agent workflows become expensive and unpredictable. I enforce these limits on every run
