# Freelancing with AI agents

# How I Bill Clients for Work My AI Agents Actually Do

I'm a freelance automation consultant, and about sixty percent of the deliverables I hand clients are generated or assembled by AI agents I've built. Not ghostwritten drafts I "polish" — actual agents running in my infrastructure, doing research, writing code, transforming data, and filing reports. Clients pay for outcomes, not keystrokes, and this is the model that's made that work sustainably.

Here's what I've learned.

## What I Mean by "AI Agent" in This Context

An agent, for my purposes, is a small program with a goal, a set of tools, and a loop. It can call an API, read a file, run code, search the web, and decide what to do next based on the result. That's different from a chatbot, which waits for you to type, and different from a Zapier flow, which just moves data along rails.

The agents I bill for do things like: pull a client's analytics export, identify anomalies, draft a written summary with charts, and email it to the account manager every Monday. Or: take a batch of support tickets, cluster them by theme, and produce a prioritized backlog with suggested responses. Or: scrape a competitor's pricing page weekly, diff it against last time, and flag changes.

None of these are clever. All of them are repeatable, and that's the point.

## The Stack

I keep this boring on purpose. Boring means I can debug it at 2 a.m.

- **Orchestration:** LangGraph for anything with branching logic, plain Python with a `while` loop for linear tasks. LangChain is fine but I find it gets in the way when I need to control retry behavior.
- **Models:** Claude Sonnet for reasoning-heavy steps, Claude Haiku for classification and extraction, GPT-4o mini as a fallback when a provider has an outage. I route by cost-per-task, not by loyalty.
- **Tools:** Playwright for scraping, `pandas` for data work, `python-docx` and `openpyxl` for deliverable generation, Resend for email delivery.
- **Memory/state:** Postgres for runs and outputs, S3 for artifacts. Every run writes a row with inputs, tool calls, token usage, and cost.
- **Observability:** Langfuse. I will not bill a client for work I can't replay.

Total infra cost per client is usually between eight and forty dollars a month. I charge between six hundred and four thousand dollars per month per engagement. Do the math.

## A Concrete Workflow: The Weekly Competitor Report

One client pays me nineteen hundred dollars a month for this. It takes me about two hours a month to maintain.

The agent does this every Monday at 6 a.m.:

1. Loads a list of twelve competitor URLs from a config file in their repo.
2. Fetches each page with Playwright, waits for JS to render, saves HTML.
3. Extracts pricing tables with a Haiku call that returns structured JSON against a schema I defined.
4. Diffs against the previous week's snapshot in Postgres.
5. If there are changes, drafts a one-page briefing with a Haiku call, then a Sonnet pass for tone and accuracy.
6. Renders to PDF, uploads to S3, emails the client's product team.

Total runtime: about four minutes. Total model cost per run: roughly eleven cents. The client previously had a junior analyst spending six hours a week doing this manually, and the output was less consistent.

When I onboarded them, I ran the agent in parallel with the analyst for three weeks and compared outputs. The agent caught two pricing changes the analyst missed. That comparison is what closed the deal, and I now do a parallel-run phase on every new engagement. It's the cheapest sales tool I have.

## How I Price This

I do not charge by the hour and I do not charge per token. I charge per deliverable or per month of service, with a written scope. Three models I actually use:

- **Fixed monthly retainer** for recurring reports and monitoring. Nineteen hundred to four thousand dollars. Includes maintenance, prompt updates when models change behavior, and one revision cycle per month.
- **Project fee** for one-off builds: a new pipeline, a research agent, a document processor. Three to twelve thousand dollars depending on complexity, with a fifteen percent deposit and milestones.
- **Performance-ish tier** for sales and lead-gen agents: a base fee plus a per-qualified-lead bonus. I only offer this when I control the qualification criteria in writing, otherwise it becomes a dispute magnet.

What I explicitly do not do: charge "per AI call." Clients cannot predict their own usage, and neither can I on day one. Flat fees remove that anxiety and let me optimize costs quietly on my side.

## The Honest Limitation

Here it is: **these agents break in ways that are invisible until a human reads the output.**

A model update will silently change extraction behavior. A competitor will redesign their pricing page and my selector logic will happily return garbage. A Haiku classification step will drift from ninety-four percent accuracy to seventy-one percent over three months and nobody notices until the client asks why their "top themes" report looks wrong.

Mitigations I actually use: schema validation on every structured output, a golden test set I rerun weekly, alerts when token usage or output length shifts more than twenty percent, and a human review step on anything client-facing for the first month of any new agent. Even with all that, I expect to spend roughly ten percent of my billed hours on maintenance and debugging that I cannot directly attribute to new features. I price for that.

If you're thinking of selling this work, budget for that invisible maintenance honestly. The agents are cheap to run. Keeping them correct is the job.
