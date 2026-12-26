# Freelancing with AI agents

# Freelancing with AI Agents: My Workflow

I started using AI agents in my freelance work after a client asked me to scrape, enrich, and format 2,000 company profiles every month. Doing it manually took me two full weekends. I built an agent that does it in about 20 minutes, with me spending five minutes reviewing the output before I send it over.

Here is how I structure freelance work around AI agents, what I charge, and where the system still needs me.

## What I mean by an AI agent

To me, an agent is not just a chatbot. It is a scripted sequence that can take an input, make decisions, use external tools, and produce a deliverable without me clicking through every step. A typical agent in my stack does three things:

1. Reads a source (a spreadsheet, a website, or an email).
2. Processes that data through an LLM API with specific instructions.
3. Writes the result somewhere useful (a Google Sheet, a Notion database, or a PDF).

I glue these steps together with Python, Playwright for browser automation, and n8n for workflow orchestration. I version-control the scripts in GitHub and invoice through Stripe.

## The client workflow

When a new client wants an agent-based solution, I follow the same five-step process.

**Step 1: Define the manual task first**
I ask the client to show me exactly how they do the work now. I record a Loom video of them performing the task once, then I break it into discrete steps. If a step requires human judgment that cannot be codified, I mark it as a checkpoint where I will review the output.

**Step 2: Build a manual version**
Before writing any agent code, I do the task myself two or three times using the tools the client already uses. This catches edge cases. For example, one client’s target website sometimes returns a CAPTCHA. I discovered that during the manual phase, so I built a fallback that alerts me instead of failing silently.

**Step 3: Scope and price**
I price by outcome, not by hour. A simple data-enrichment agent that runs once a week usually quotes between $600 and $1,200. A multi-step outreach agent that finds prospects, drafts personalized messages, and logs replies typically ranges from $1,500 to $3,000. I include one month of maintenance in the price. After that, I charge a monthly retainer—usually $100 to $250 depending on how often the agent runs and how brittle the source systems are.

**Step 4: Build and test**
I build the agent in a staging environment using dummy data. I run it at least ten times with different inputs to check for failure modes. If the agent scrapes a website, I test what happens when a page loads slowly or when a field is missing. I only deliver after the agent produces correct results five times in a row without intervention.

**Step 5: Handoff with a runbook**
I give the client a one-page runbook that explains what the agent does, where it runs, what to do if it stops, and how to contact me. I also record a short video showing them where to find the output and how to spot-check it.

## A concrete example

One client runs a niche job board. They needed weekly summaries of new hiring trends from five different career pages. I built an agent that:

- Opens each career page with Playwright.
- Extracts job titles, dates, and departments.
- Sends the raw text to an LLM API with a prompt to categorize trends and flag unusual hiring spikes.
- Writes a formatted summary to a shared Notion page every Monday morning.

The client pays me $900 upfront
